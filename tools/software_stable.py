"""Qualify software from a verified main run and matching test results.

Use only operator-trusted Actions exports. Local replay does not authenticate
the origin of the supplied records. Production approval is a separate profile.
"""
import hashlib
import io
import json
import math
from pathlib import PurePosixPath
from zipfile import ZipFile

from manual_structure import check_manual
from rc_candidate import require
from rc_external_evidence import PACKAGE_VERSION

PROFILE = 'software-stable'
VERSION = '0.1.0'


def recovery(record, commit, run):
    require(record['commit'] == commit and record['version'] == VERSION
            and record['workflow_run'] == run and record['database_mode'] == 'postgres:18-alpine',
            'wrong recovery source')
    require(record['api_processes'] == 2 and
            record['participants'] == record['initial_connections'] == record['final_connections'] == 500,
            'lost client connections')
    for phase in ('before_stop_votes', 'reattach_B', 'retries_on_B', 'new_votes_on_B', 'all_retries_on_A'):
        require(record[phase]['n'] == (500 if phase == 'all_retries_on_A' else 250),
                'incomplete recovery phase ' + phase)
    require(record['readback_B_before_stop'] == record['readback_B_after_retries'] == 250
            and record['readback_B_before_restart'] == 500 and record['final_readbacks'] == [500, 500],
            'vote count mismatch')
    browser = record['browser']
    require(all(browser[key] is True for key in ('joined', 'same_page', 'new_activity_visible'))
            and math.isfinite(browser['recovered_ms'])
            and browser['recovered_ms'] >= browser['outage_ms'] >= 2200, 'browser recovery failed')
    return dict(connections=500, unique_votes=500, retries=750, browser_ms=browser['recovered_ms'])


def archive(root, filename, report, name):
    payload = (root / filename).read_bytes()
    matches = [a for a in report['artifacts'] if a['name'] == name]
    require(len(matches) == 1 and len(payload) == matches[0]['bytes']
            and 'sha256:' + hashlib.sha256(payload).hexdigest() == matches[0]['digest'],
            'artifact mismatch for ' + name)
    return ZipFile(io.BytesIO(payload))


def restore(z):
    require(z.namelist() == ['quorivio-dr-rehearsal.json'], 'unexpected restore archive')
    data = json.loads(z.read(z.namelist()[0]))
    require(data['format'] == 'quorivio-dr-rehearsal' and data['version'] == 1
            and data['status'] == 'restore_completed' and data['objects_verified'] >= 2
            and data['age_threshold_met'] is True and data['restore_duration_threshold_met'] is True
            and 0 <= data['backup_age_seconds_at_start'] <= data['age_threshold_seconds'] <= 3600
            and 0 <= data['restore_command_seconds'] <= data['restore_duration_threshold_seconds'] <= 120,
            'restore measurements failed')
    return dict(objects=data['objects_verified'], command_seconds=data['restore_command_seconds'])


def manuals(z, commit):
    import fitz
    files = {PurePosixPath(n).name: n for n in z.namelist()}
    require(len(files) == len(z.namelist()), 'ambiguous manual archive')
    meta = json.loads(z.read(files['capture.json']))
    require(meta['commit'] == commit and meta['version'] == VERSION and len(meta['shots']) == 25,
            'wrong manual capture')
    for stem, item in meta['shots'].items():
        require(hashlib.sha256(z.read(files[stem + '.png'])).hexdigest() == item['sha256'],
                'capture checksum mismatch')
    pages = {}
    for role in ('admin', 'presenter', 'user'):
        for lang in ('it', 'en'):
            name = f'{role}-guide.{lang}.pdf'
            with fitz.open(stream=z.read(files[name]), filetype='pdf') as pdf:
                check_manual(pdf, lang, VERSION)
                pages[name] = len(pdf)
    return dict(captures=len(meta['shots']), pages=pages)


def qualify(technical, root):
    require(technical['profile'] == 'virtual-rc' and technical['release_candidate_ready'] is True
            and technical['version'] == VERSION == PACKAGE_VERSION
            and technical['score'] == 100 and technical['accepted_gates'] == technical['gate_count'] == 60
            and technical['required_jobs'] == 14 and len(technical['checks']) == 72,
            'incomplete software campaign')
    sha = technical['commit']
    record = (root / 'recovery.json').read_bytes()
    lab = recovery(json.loads(record), sha, technical['workflow'])
    with archive(root, 'manuals.zip', technical, 'quorivio-live-manuals-' + sha) as z:
        guides = manuals(z, sha)
    with archive(root, 'dr.zip', technical, 'dr-rehearsal-ci-only') as z:
        dr = restore(z)
    # Derive a separate result without modifying the production ledger.
    result = dict(technical)
    result['production'] = result.pop('stable')
    result.update(profile=PROFILE, software_ready=True, authorizes_deployment=False,
                  authorizes_publication=False, evidence_scope='software only, simulated external services',
                  recovery=lab, recovery_sha256=hashlib.sha256(record).hexdigest(),
                  manuals=guides, restore=dr)
    return result


def live_results(technical):
    """Fetch only the two archives and the aggregate recovery record via gh."""
    import subprocess
    from tempfile import TemporaryDirectory
    from rc_candidate import REPO

    def get(path):
        return subprocess.check_output(['gh', 'api', '--hostname', 'github.com',
                                        f'repos/{REPO}/actions/{path}'], timeout=180)

    with TemporaryDirectory() as tmp:
        from pathlib import Path
        root = Path(tmp)
        for key, name in [('manuals.zip', 'quorivio-live-manuals-' + technical['commit']),
                          ('dr.zip', 'dr-rehearsal-ci-only')]:
            entry, = [a for a in technical['artifacts'] if a['name'] == name]
            artifact = int(entry['url'].rsplit('/', 1)[1])
            (root / key).write_bytes(get(f'artifacts/{artifact}/zip'))
        job = int(technical['checks']['p262']['url'].split('/job/')[1].split('#')[0])
        marker = b'PASS stable recovery '
        rows = [line.partition(marker)[2] for line in get(f'jobs/{job}/logs').splitlines() if marker in line]
        require(len(rows) == 1, 'expected a single recovery result in the job log')
        (root / 'recovery.json').write_bytes(rows[0])
        return qualify(technical, root)
