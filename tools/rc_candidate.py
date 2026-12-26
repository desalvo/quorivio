#!/usr/bin/env python3
"""Build a private, non-attesting RC dossier from one completed main push."""
import argparse
import json
import re
import subprocess
from pathlib import Path

from rc_external_evidence import COMMIT, FACETS, SAFE_SUFFIXES, import_attachment, new_packet, _read_pinned_regular
from rc_operator_acceptance import OBJECTIVES

REPO = 'desalvo/quorivio'
API = f'https://api.github.com/repos/{REPO}/actions'
WEB = f'https://github.com/{REPO}/actions'
# The numeric suffixes are stable local identifiers. Match by exact step name,
# then take the real step number from Actions, even after workflow reordering.
JOBS = {
    'p': 'Production quality gate',
    'av': 'Real ClamAV signature and production fail-closed acceptance (opt-in)',
    'api': 'Kubernetes real API manifest schema (opt-in)',
    'haproxy': 'Kubernetes live HAProxy Technologies two-worker ingress and failover (opt-in)',
    'tlsng': 'Kubernetes real HTTPS ingress and failover (nginx, opt-in)',
    'tlsha': 'Kubernetes real HTTPS ingress and failover (haproxytech, opt-in)',
    'img': 'Container build gate',
    'web': 'Native Firefox and WebKit acceptance (opt-in)',
    'nginx': 'Kubernetes live two-worker NGINX ingress and failover (opt-in)',
    'amd': 'Native OCI runtime on amd64 (opt-in)',
    'pod': 'Rootless Podman PostgreSQL runtime acceptance (opt-in)',
    'kind': 'Kubernetes live single-node runtime and pod replacement (opt-in)',
    'arm': 'Native OCI runtime on arm64 (opt-in)',
    'summary': 'Full automatic RC campaign acceptance summary (opt-in)',
}

STEPS = {
    'amd6': 'Execute native non-root runtime with PostgreSQL 18 and HTTP/security probes',
    'api4': 'Kubernetes server-side schema and admission checks',
    'arm6': 'Execute native non-root runtime with PostgreSQL 18 and HTTP/security probes',
    'av6': 'Verify clean upload and EICAR detection through real ClamAV INSTREAM',
    'haproxy7': 'Exercise HAProxy Technologies real virtual host routing and API pod recovery',
    'img10': 'Scan converter image',
    'img11': 'Export scanned Docker images as portable archives [full-ci]',
    'img12': 'Upload portable Docker images [full-ci]',
    'img8': 'RC341 real Chromium PDF/PPTX export in isolated converter image (mandatory)',
    'img9': 'Scan runtime image',
    'kind6': 'Boot PostgreSQL 18 and two API replicas; exercise service and pod replacement',
    'nginx7': 'Exercise strict multiworker rollout, asset visibility, real NGINX ingress and pod recovery',
    'p185': 'Validate deterministic backup tampering and fail-closed mirror before npm',
    'p226': 'PostgreSQL federated identity link and revocation acceptance',
    'p227': 'PostgreSQL federated identity management HTTP acceptance',
    'p234': 'RC297 Chromium pie screen-reader list and unchanged desktop geometry',
    'p236': 'RC298 real PostgreSQL and compiled React pie accessibility acceptance',
    'p237': 'RC299 real participant votes to live presenter PostgreSQL pie',
    'p238': 'RC307 real bars editor-preview-presenter consistency and workspace recovery',
    'p239': 'Capture real app screenshots for the manuals',
    'p240': 'Generate IT/EN PDF manuals with verified real screenshots',
    'p241': 'Publish build-matched real screenshots and six manuals',
    'p242': 'PostgreSQL RC71 session reset and one-shot timer lifecycle acceptance',
    'p243': 'PostgreSQL and real TLS SMTP email MFA lifecycle acceptance',
    'p244': 'PostgreSQL TLS SMTP password recovery and session revocation acceptance',
    'p245': 'PostgreSQL session retention and durable erasure outbox acceptance',
    'p247': 'PostgreSQL audience Q&A concurrency, moderation, privacy and pagination',
    'p248': 'PostgreSQL timed-widget fairness, retry and topic concurrency acceptance',
    'p249': 'PostgreSQL editor concurrent authoring and conflict E2E',
    'p253': 'Chromium editor PostgreSQL persistence and conflict acceptance (opt-in)',
    'p258': 'PostgreSQL two-replica WebSocket and privacy E2E',
    'p260': 'PostgreSQL two-replica quiet live snapshot freshness (opt-in)',
    'p261': 'Optional 500-participant PostgreSQL/WebSocket acceptance',
    'p262': 'Optional sustained 500-participant global-latency SLO acceptance',
    'p263': 'PostgreSQL two-replica graceful rolling SIGTERM acceptance',
    'p265': 'PostgreSQL 18 disaster recovery backup and restore acceptance',
    'p266': 'Upload sanitized disposable DR rehearsal metrics',
    'p269': 'Vulnerability gate (high and critical)',
    'p274': 'RC205 imported raster slide round-trip and editability',
    'p278': 'Verify RC104 native editable rich-text PowerPoint roundtrip',
    'p284': 'Detect credential leaks',
    'pod5': 'Execute rootless Podman and PostgreSQL 18 application acceptance',
    'summary3': 'Fail closed on skipped, cancelled or failed RC campaign jobs',
    'tlsha6': 'Exercise real TLS/SNI, invalid-host refusal and pod replacement over HTTPS',
    'tlsng6': 'Exercise real TLS/SNI, invalid-host refusal and pod replacement over HTTPS',
    'web10': 'Native Firefox and WebKit page thumbnail reorder and readback acceptance',
    'web11': 'RC301 native Firefox and WebKit readable pie legends',
    'web8': 'Native browser keyboard, modal, public slide and reading acceptance',
}

CHECKS = {
    'A1': ('p249', 'p253', 'p238'),
    'A2': ('p253', 'web10'),
    'A3': ('p238', 'p274', 'img8'),
    'A4': ('p234', 'p253', 'web8'),
    'B1': ('p258', 'p260', 'p262', 'p263'),
    'B2': ('p242', 'p248', 'p258'),
    'B3': ('p236', 'p237', 'web11'),
    'B4': ('p261', 'p262', 'nginx7', 'haproxy7'),
    'C1': ('p244', 'p258'),
    'C2': ('p243', 'p258'),
    'C3': ('p226', 'p227', 'p258'),
    'C4': ('av6', 'nginx7', 'p185'),
    'D2': ('p185', 'p265', 'p266'),
    'D3': ('api4', 'kind6', 'tlsng6', 'tlsha6', 'amd6', 'arm6', 'pod5'),
    'D4': ('p269', 'p284', 'img9', 'img10', 'web8', 'p278'),
    'D5': ('p239', 'p240', 'p241'),
    'D6': ('p245', 'p247', 'p265'),
    'build': ('img11', 'img12', 'summary3'),
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def success(item):
    return item.get('status') == 'completed' and item.get('conclusion') == 'success'


def positive(value):
    return type(value) is int and value > 0


def collect(commit, snapshot):
    require(COMMIT.fullmatch(commit) and snapshot['commit'] == commit, 'unexpected revision')
    run = snapshot['run']
    rid = run['id']
    require(positive(rid) and success(run) and run['name'] == 'Quorivio CI and Docker Hub'
            and run['jobs_url'] == f'{API}/runs/{rid}/jobs', 'unexpected workflow')
    require(run['head_sha'] == commit and run['head_branch'] == 'main' and run['event'] == 'push',
            'expected a main push')
    url = f'{WEB}/runs/{rid}'
    jobs = {}
    seen = set()
    for item in snapshot['jobs']:
        require(item['run_id'] == rid and positive(item['id']) and item['id'] not in seen
                and item['name'] not in jobs, 'duplicate or unrelated job')
        seen.add(item['id'])
        jobs[item['name']] = item
        if item['name'] in JOBS.values():
            require(success(item), 'required job did not pass: ' + item['name'])
        else:
            require(item['status'] == 'completed' and item['conclusion'] == 'skipped',
                    'unexpected active job or publication')
    require(set(JOBS.values()) <= jobs.keys(), 'incomplete campaign')
    require(CHECKS.keys() == FACETS.keys() | {'build'}, 'gate inventory drift')
    links = {}
    for key, name in STEPS.items():
        job = jobs[JOBS[key.rstrip('0123456789')]]
        matches = [s for s in job['steps'] if s['name'] == name]
        require(len(matches) == 1 and success(matches[0]), 'missing or failed step: ' + name)
        number = matches[0]['number']
        require(positive(number) and sum(s['number'] == number for s in job['steps']) == 1,
                'invalid step number')
        links[key] = dict(name=name, job=job['name'], url=f"{url}/job/{job['id']}#step:{number}:1")
    files = []
    for name in ('quorivio-docker-images-' + commit, 'quorivio-live-manuals-' + commit, 'dr-rehearsal-ci-only'):
        matches = [a for a in snapshot['artifacts'] if a['name'] == name]
        require(len(matches) == 1, 'missing or ambiguous artefact: ' + name)
        a = matches[0]
        source = a['workflow_run']
        require(source['head_sha'] == commit and source['head_branch'] == 'main' and source['id'] == rid
                and source['repository_id'] == source['head_repository_id'] == 1429561500
                and positive(a['id']) and a['url'] == f"{API}/artifacts/{a['id']}"
                and a['expired'] is False and positive(a['size_in_bytes'])
                and re.fullmatch('sha256:[0-9a-f]{64}', a['digest']), 'bad artefact: ' + name)
        files.append(dict(name=name, digest=a['digest'], bytes=a['size_in_bytes'],
                          expires=a['expires_at'], url=f"{url}/artifacts/{a['id']}"))
    require(len({f['url'] for f in files}) == 3, 'reused artefact')
    return dict(schema='quorivio-technical-rc-v1', commit=commit, workflow=url,
                required_jobs=len(JOBS), checks=links, artifacts=files,
                certifies_release=False, build=CHECKS['build'],
                gates={g: dict(objective=OBJECTIVES[g][0], checks=CHECKS[g],
                               external_required=facets) for g, facets in FACETS.items()})


def fetch(commit, rid):
    require(positive(rid), 'invalid run id')

    def get(path):
        return json.loads(subprocess.check_output(
            ['gh', 'api', '--hostname', 'github.com', f'repos/{REPO}/actions/runs/{rid}' + path],
            timeout=60))

    run = get('')
    require(run['id'] == rid and run['head_sha'] == commit, 'unexpected run')
    data = dict(run=run, commit=commit)
    for name in ('jobs', 'artifacts'):
        page = get('/' + name + '?per_page=100')
        require(len(page[name]) == page['total_count'], 'incomplete response')
        data[name] = page[name]
    return data


def write_dossier(report, destination, inbox=None):
    """Import redacted files from a SHA-specific drop folder. Never set votes."""
    packet = new_packet(report['commit'])
    sources = {}
    if inbox is not None:
        require(inbox.is_dir() and not inbox.is_symlink() and inbox.name == report['commit'],
                'use a private directory named after the complete commit')
        allowed = {f'{g}_{f}': (g, f) for g, facets in FACETS.items() for f in facets}
        for path in inbox.iterdir():
            require(path.stem in allowed and path.suffix.lower() in SAFE_SUFFIXES and path.is_file()
                    and not path.is_symlink() and allowed[path.stem] not in sources,
                    'invalid or duplicate review input')
            sources[allowed[path.stem]] = path
    require(not destination.resolve().is_relative_to(Path(__file__).resolve().parents[1]),
            'keep the private dossier outside this repository')
    digests = {key: _read_pinned_regular(path) for key, path in sources.items()}
    require(len(set(digests.values())) == len(sources), 'duplicate evidence content')
    destination.mkdir(mode=0o700, exist_ok=False)
    for name, body in [('technical', report), ('reviews', packet)]:
        (destination / (name + '.json')).write_text(json.dumps(body, indent=2) + '\n', encoding='utf8')
    for (gate, facet), path in sources.items():
        relative = import_attachment(destination, gate, facet, path)
        require(_read_pinned_regular(destination / relative) == digests[gate, facet],
                'changed evidence content')
    lines = ['# Quorivio · technical checks / prove tecniche', '',
             f"[{report['commit']}]({report['workflow']})", '',
             'Independent approval pending / Approvazione indipendente in sospeso.', '']
    for gate, item in report['gates'].items():
        lines.extend([f"## {gate} · {item['objective']}", ''])
        for key in item['checks']:
            step = report['checks'][key]
            lines.append(f"- [{step['name']}]({step['url']})")
        lines.extend(['', 'Independent evidence / Prove indipendenti', ''])
        for facet in item['external_required']:
            state = 'received / ricevuto' if (gate, facet) in sources else 'missing / mancante'
            lines.append(f'- `{gate}_{facet}` — {state}')
        lines.append('')
    (destination / 'CHECKS.md').write_text('\n'.join(lines), encoding='utf8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--inbox', type=Path, help='optional SHA-named private folder of redacted evidence')
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--run', type=int)
    source.add_argument('--snapshot', type=Path, help='trusted offline Actions export, no authenticity guarantee')
    args = parser.parse_args()
    data = json.loads(args.snapshot.read_text()) if args.snapshot else fetch(args.commit, args.run)
    report = collect(args.commit, data)
    write_dossier(report, args.out, args.inbox)
    print(f"{len(report['checks'])} automatic checks, {len(report['gates'])} reviews pending")


if __name__ == '__main__':
    main()
