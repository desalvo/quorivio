"""Owner-approved virtual RC gate. Never grants stable or publishing approval."""
from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime, timezone

from rc_candidate import CHECKS, SUBGATES, STEPS, collect, fetch, require
from rc_external_evidence import FACETS, PACKAGE_VERSION
from rc_gate_audit import ROOT, LEDGER

PROFILE = 'virtual-rc'
VERSION = '0.1.0'


def verify_contract():
    """Check all gate identities, scopes and weights before admitting any run."""
    ledger = json.loads(LEDGER.read_text(encoding='utf-8'))['gates']
    mapping = {**SUBGATES, **{key: CHECKS[key] for key in FACETS}}
    require(len(ledger) == len(mapping) == 60 and {g['id'] for g in ledger} == mapping.keys(),
            'incomplete or duplicated RC gates')
    require(SUBGATES.keys().isdisjoint(FACETS) and set(CHECKS) == FACETS.keys() | {'build'},
            'inconsistent independent scope')
    require(all(g['status'] in (('accepted', 'partial') if g['id'] in FACETS else ('accepted',))
                and g['evidence'] and g['weight'] > 0 for g in ledger), 'unresolved gate or missing basis')
    require(sum(g['weight'] for g in ledger) == 100 and all(mapping.values()) and CHECKS['build']
            and set().union(*mapping.values(), CHECKS['build']) == STEPS.keys(), 'coverage drift')
    lock = json.loads((ROOT / 'package-lock.json').read_text())
    require(VERSION == PACKAGE_VERSION == lock['version'], 'candidate version mismatch')
    for name in ('', 'apps/api', 'apps/web'):
        package = json.loads((ROOT / name / 'package.json').read_text())
        require(package['version'] == lock['packages'][name]['version'] == VERSION, 'workspace version mismatch')
    chart = (ROOT / 'helm/quorivio/Chart.yaml').read_text()
    require(f'appVersion: "{VERSION}"' in chart.splitlines() and f'version: {VERSION}' in chart.splitlines()
            and f'className="version">{VERSION}</span>' in (ROOT / 'apps/web/src/main.tsx').read_text(),
            'Helm or runtime version mismatch')
    return ledger, mapping


def evaluate(commit, data, stable, origin):
    ledger, mapping = verify_contract()
    require(not stable['missing_required_files'] and stable['gate_count'] == len(ledger),
            'incomplete source checkout')
    require(data['run']['workflow_id'] == 392773894, 'unexpected workflow identity')
    technical = collect(commit, data)
    now = datetime.now(timezone.utc)
    for artifact in technical['artifacts']:
        expiry = datetime.fromisoformat(artifact['expires'].replace('Z', '+00:00'))
        require(expiry.tzinfo is not None and expiry > now, 'expired evidence')
    # No partial credit. Only an exact, successful step can satisfy a reference.
    rows = []
    for gate in ledger:
        keys = mapping[gate['id']]
        require(all(technical['checks'][k]['url'] for k in keys), 'unverified step')
        rows.append(dict(id=gate['id'], area=gate['area'], weight=gate['weight'],
                         status='accepted', checks=list(keys)))
    points = sum(r['weight'] for r in rows if r['status'] == 'accepted')
    return dict(profile=PROFILE, version=VERSION, commit=commit, source=origin,
                workflow=technical['workflow'], required_jobs=technical['required_jobs'],
                release_candidate_ready=points == 100 and len(rows) == len(ledger),
                score=points, gate_count=len(ledger), accepted_gates=len(rows),
                gates=rows, checks=technical['checks'], build=technical['build'],
                artifacts=technical['artifacts'], missing_required_files=[], unaccepted_gates=[],
                stable=dict(maintainer_review=stable.get('maintainer_review'),
                            ready=stable['release_candidate_ready'], score=stable['score'],
                            accepted_gates=stable['accepted_gates'], gate_count=stable['gate_count'],
                            outstanding=stable['unaccepted_gates'], independent_evidence=FACETS),
                authorizes_publication=False, authorizes_deployment=False)


def verify(commit, run_id, export, stable):
    """Use a clean checkout and a live run or a trusted export obtained by the operator."""
    require(isinstance(commit, str) and re.fullmatch('[a-f0-9]{40}', commit), 'full commit SHA required')

    def git(*args):
        return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()

    require(git('rev-parse', 'HEAD') == commit and not git('status', '--porcelain', '--untracked-files=no'),
            'candidate requires an unchanged checkout at the requested SHA')
    message = git('log', '-1', '--format=%B')
    require('[full-ci]' in message and '[publish-docker]' not in message, 'nonpublishing full CI required')
    from verify_rc_cycle293_inventory import verify_source
    verify_source()
    if export is not None:
        data = json.loads(export.read_text(encoding='utf-8'))
        origin = 'operator-trusted GitHub Actions export (origin not authenticated by offline replay)'
    else:
        data = fetch(commit, run_id)
        origin = 'GitHub Actions API'
    return evaluate(commit, data, stable, origin)
