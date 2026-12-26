"""Regression tests for the owner-approved virtual RC and stable separation."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rc_virtual as virtual
from rc_release_preflight import preflight
from rc_external_evidence import new_packet
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_rc345_candidate import SHA, sample


def run_data():
    data = sample()
    data['run']['workflow_id'] = 392773894
    for a in data['artifacts']:
        a['expires_at'] = '2099-01-01T00:00:00Z'
    return data


class VirtualRC(unittest.TestCase):
    def test_scopes_and_evidence(self):
        stable = preflight()
        before = json.dumps(stable)
        result = virtual.evaluate(SHA, run_data(), stable, 'fixture')
        self.assertTrue(result['release_candidate_ready'])
        self.assertEqual((result['score'], result['accepted_gates'], result['gate_count']), (100, 60, 60))
        self.assertEqual(len(result['checks']), 72)
        self.assertEqual(set(result['checks']), set(result['build']).union(*(g['checks'] for g in result['gates'])))
        self.assertFalse(result['authorizes_publication'] or result['authorizes_deployment'])
        self.assertEqual(before, json.dumps(stable))
        self.assertFalse(result['stable']['ready'])
        self.assertEqual(result['stable']['score'], stable['score'])
        self.assertEqual(sum(map(len, result['stable']['independent_evidence'].values())), 50)
        self.assertEqual(new_packet(SHA)['version'], result['version'])

    def test_each_of_the_72_checks_is_required(self):
        data = run_data()
        for job in data['jobs']:
            for step in job['steps']:
                with self.subTest(check=step['name']):
                    step['conclusion']='skipped'
                    with self.assertRaises(ValueError):
                        virtual.evaluate(SHA, data, preflight(), 'fixture')
                    step['conclusion']='success'

    def test_reject_stale_wrong_workflow_missing_source_and_wrong_commit(self):
        for mutation in ('expired','workflow','missing','sha'):
            data, stable = run_data(), preflight()
            if mutation == 'expired':
                data['artifacts'][1]['expires_at']='2000-01-01T00:00:00Z'
            if mutation == 'workflow':
                data['run']['workflow_id'] += 1
            if mutation == 'missing':
                stable['missing_required_files'].append('helm')
            if mutation == 'sha':
                data['jobs'][0]['run_id'] += 1
            with self.assertRaises(ValueError):
                virtual.evaluate(SHA, data, stable, 'fixture')

    def test_missing_mapping_and_version_mismatch(self):
        with patch.dict(virtual.SUBGATES, {'D1': ()}), self.assertRaises(ValueError):
            virtual.verify_contract()
        with patch.object(virtual, 'VERSION', '0.1.0-dev'), self.assertRaises(ValueError):
            virtual.verify_contract()

    def test_reject_stale_checkout_before_fetch(self):
        with patch.object(virtual, 'fetch') as fetch, patch.object(virtual.subprocess, 'check_output', return_value='b'*40):
            with self.assertRaises(ValueError):
                virtual.verify(SHA, 42, None, preflight())
            fetch.assert_not_called()
