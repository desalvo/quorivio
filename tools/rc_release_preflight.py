#!/usr/bin/env python3
"""Separate software, virtual RC and production acceptance. Default to the independent gate."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
from rc_gate_audit import audit, LEDGER, ROOT
from rc_external_evidence import verify_packet, PACKAGE_VERSION

REQUIRED = (
 'README.md', 'README.it.md', 'docs/GDPR.en.md', 'docs/GDPR.it.md',
 'docs/DEVELOPMENT_STATUS.md', 'docs/DEVELOPMENT_STATUS.it.md',
 'docs/RC_GATE_MATRIX.json', '.github/workflows/ci.yml',
 'apps/api/src/schema.sql', 'apps/api/src/asset-erasure.ts',
 'tools/ci_retention_postgres.mjs', 'helm', 'compose.yaml', 'Dockerfile',
)

def preflight(root: Path = ROOT, ledger: Path = LEDGER,
              evidence_dir: Path | None = None, release_commit: str | None = None) -> dict:
    # Explicitly do not infer a gate is accepted from a passing test or CI.
    result = audit() if root == ROOT and ledger == LEDGER else _audit_custom(ledger)
    doc = json.loads(ledger.read_text(encoding='utf-8'))
    missing = [rel for rel in REQUIRED if not (root / rel).exists()]
    unaccepted = [
        {'id': gate['id'], 'area': gate['area'], 'status': gate['status'],
         'remaining': gate['remaining']}
        for gate in doc['gates'] if gate['status'] != 'accepted'
    ]
    # Optional external packet is ALWAYS incomplete by default.  Strict RC
    # cannot be granted solely by editing gate statuses in a JSON ledger.
    proof = {'packet_valid': False, 'reason': 'No independently reviewed evidence packet supplied'}
    if evidence_dir is not None and release_commit is not None:
        proof = verify_packet(evidence_dir, ledger_path=ledger, expected_commit=release_commit)
    elif evidence_dir is not None:
        proof = {'packet_valid': False, 'reason': 'Exact reviewed release commit missing'}
    # A maintainer decision is recorded separately from per-environment evidence.
    record = root / 'docs/validation/RC2_OWNER_REVIEW.json'
    owner = json.loads(record.read_text()) if record.is_file() else None
    if owner and owner.get('version') != PACKAGE_VERSION:
        owner = None
    return {'profile': 'stable', 'maintainer_review': owner, 'release_candidate_ready': not missing and not unaccepted and proof['packet_valid'],
            'score': result['score'], 'external_evidence': proof, 'missing_required_files': missing,
            'unaccepted_gates': unaccepted, 'gate_count': len(doc['gates']),
            'accepted_gates': len(doc['gates']) - len(unaccepted),
            'policy': 'Stable release requires every gate accepted with reviewed evidence; local tests alone never promote gates.'}

def _audit_custom(ledger: Path) -> dict:
    from rc_gate_audit import VALID
    doc=json.loads(ledger.read_text(encoding='utf-8'))
    assert sum(g['weight'] for g in doc['gates']) == 100
    assert all(g['status'] in VALID and g.get('evidence') and g.get('remaining') for g in doc['gates'])
    return {'score':round(sum(g['weight']*VALID[g['status']] for g in doc['gates']),2)}

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--strict', action='store_true', help='fail unless every RC gate is accepted')
    parser.add_argument('--output', type=Path, help='write JSON report to this path')
    parser.add_argument('--evidence-dir', type=Path,
                        help='private external-review packet directory (not stored in Git)')
    parser.add_argument('--commit', help='exact reviewed 40-character commit SHA')
    parser.add_argument('--profile', choices=('stable','production','virtual-rc','software-stable'), default='stable')
    parser.add_argument('--software-dir', type=Path, help='trusted recovery.json, manuals.zip and dr.zip')
    source=parser.add_mutually_exclusive_group()
    source.add_argument('--run', type=int, help='completed GitHub Actions main push run ID')
    source.add_argument('--trusted-actions-export', type=Path,
                        help='offline replay of a trusted Actions API export, never untrusted input')
    args=parser.parse_args()
    evidence_dir = args.evidence_dir or (Path(os.environ['QUORIVIO_RC_EVIDENCE_DIR'])
                      if os.environ.get('QUORIVIO_RC_EVIDENCE_DIR') else None)
    expected_commit = args.commit or os.environ.get('GITHUB_SHA')
    if args.profile in ('virtual-rc','software-stable'):
        if not expected_commit or not (args.run or args.trusted_actions_export):
            parser.error('selected profile requires --commit and --run or --trusted-actions-export')
    elif args.run is not None or args.trusted_actions_export:
        parser.error('Actions evidence requires virtual-rc or software-stable')
    elif args.strict and (evidence_dir is None or not expected_commit):
        parser.error('--strict requires evidence dir and reviewed commit (or QUORIVIO_RC_EVIDENCE_DIR and GITHUB_SHA)')
    if bool(args.software_dir) != (args.profile == 'software-stable' and bool(args.trusted_actions_export)):
        parser.error('--software-dir is required exclusively for offline software-stable replay')
    report=preflight(evidence_dir=evidence_dir, release_commit=expected_commit)
    if args.profile in ('virtual-rc','software-stable'):
        from rc_virtual import verify
        try:
            report=verify(expected_commit, args.run, args.trusted_actions_export, report)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            parser.error(f'virtual RC verification failed: {exc}')
        if args.profile == 'software-stable':
            from software_stable import qualify, live_results
            import subprocess
            from zipfile import BadZipFile
            try:
                report=qualify(report, args.software_dir) if args.software_dir else live_results(report)
            except (ValueError, KeyError, TypeError, OSError, BadZipFile, RuntimeError, subprocess.SubprocessError) as exc:
                parser.error(f'software verification failed: {exc}')
    elif args.profile == 'production':
        report['profile']='production'
    rendered=json.dumps(report,indent=2,ensure_ascii=False)
    print(rendered)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(rendered+'\n',encoding='utf-8')
    return 0 if not args.strict or report['release_candidate_ready'] else 2

if __name__ == '__main__':
    raise SystemExit(main())
