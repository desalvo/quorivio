"""Offline regression fixtures. No fixture is a release receipt."""
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import fitz

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
import software_stable as sw
from manual_structure import check_manual
from rc_release_preflight import preflight
from rc_virtual import evaluate
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_virtual_rc import run_data, SHA


def fixture(workflow):
    record = dict(commit=SHA, version='0.1.0', workflow_run=workflow, database_mode='postgres:18-alpine',
                  participants=500, initial_connections=500, final_connections=500, api_processes=2,
                  readback_B_before_stop=250, readback_B_after_retries=250,
                  readback_B_before_restart=500, final_readbacks=[500, 500],
                  browser=dict(joined=True, same_page=True, new_activity_visible=True,
                               outage_ms=2200, recovered_ms=3200))
    for phase in ('before_stop_votes', 'reattach_B', 'retries_on_B', 'new_votes_on_B', 'all_retries_on_A'):
        record[phase] = dict(n=500 if phase == 'all_retries_on_A' else 250)
    return record


def archive(name, value):
    data = io.BytesIO()
    with ZipFile(data, 'w') as z:
        z.writestr(name, json.dumps(value))
    return data.getvalue()


class SoftwareScope(unittest.TestCase):
    def test_strict_scope_preserves_production(self):
        rc = evaluate(SHA, run_data(), preflight(), 'fixture')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'recovery.json').write_text(json.dumps(fixture(rc['workflow'])))
            for path, prefix, payload in (
                ('manuals.zip', 'quorivio-live-', archive('capture.json', {})),
                ('dr.zip', 'dr-rehearsal-', archive('quorivio-dr-rehearsal.json',
                     dict(format='quorivio-dr-rehearsal', version=1, status='restore_completed',
                          objects_verified=2, age_threshold_met=True, restore_duration_threshold_met=True,
                          backup_age_seconds_at_start=1, age_threshold_seconds=3600,
                          restore_command_seconds=.5, restore_duration_threshold_seconds=120)))):
                entry = next(x for x in rc['artifacts'] if x['name'].startswith(prefix))
                entry.update(bytes=len(payload), digest='sha256:' + hashlib.sha256(payload).hexdigest())
                (root / path).write_bytes(payload)
            before = copy.deepcopy(rc)
            with self.assertRaises((ValueError, KeyError)):
                sw.qualify(rc, root)
            with patch.object(sw, 'manuals', return_value={'captures': 25}):
                report = sw.qualify(rc, root)
                self.assertEqual(before, rc)
                self.assertTrue(report['software_ready'])
                self.assertFalse(report['production']['ready'])
                self.assertFalse(report['authorizes_publication'] or report['authorizes_deployment'])
                (root / 'dr.zip').write_bytes(b'changed')
                with self.assertRaisesRegex(ValueError, 'artifact mismatch'):
                    sw.qualify(rc, root)

    def test_reject_stale_or_partial_recovery(self):
        for key, wrong in [('commit', '0'*40), ('version', '0.1.0-rc.2'), ('workflow_run', 'other'),
                           ('final_connections', 499), ('final_readbacks', [500,501]),
                           ('retries_on_B', {'n':249}), ('readback_B_after_retries',251)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                sw.recovery({**fixture('run'), key: wrong}, SHA, 'run')
        for key in ('joined', 'same_page', 'new_activity_visible'):
            rec = fixture('run')
            rec['browser'][key] = False
            with self.assertRaises(ValueError):
                sw.recovery(rec, SHA, 'run')

    def test_edition_is_an_exact_version(self):
        with fitz.open(ROOT/'docs/manuals/admin-guide.en.pdf') as doc:
            for partial in ('0.1', '1.0', '0.1.0-rc.2'):
                with self.assertRaisesRegex(ValueError, 'edition'):
                    check_manual(doc, 'en', partial)

    def test_disallow_inconsistent_restore_timing(self):
        data = dict(format='quorivio-dr-rehearsal', version=1, status='restore_completed',
                    objects_verified=2, age_threshold_met=True, restore_duration_threshold_met=True,
                    backup_age_seconds_at_start=1, age_threshold_seconds=3600,
                    restore_command_seconds=121, restore_duration_threshold_seconds=120)
        with ZipFile(io.BytesIO(archive('quorivio-dr-rehearsal.json',data))) as z:
            with self.assertRaisesRegex(ValueError,'restore measurements'):
                sw.restore(z)
