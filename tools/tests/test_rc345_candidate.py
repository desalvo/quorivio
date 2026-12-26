"""Non-attesting acceptance dossier and exact revision checks."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rc_candidate as rc
from rc_external_evidence import verify_packet

SHA = 'a' * 40


def sample():
    ok = dict(status='completed', conclusion='success')
    run = dict(**ok, name='Quorivio CI and Docker Hub', id=9, head_sha=SHA, event='push',
               head_branch='main', jobs_url=f'{rc.API}/runs/9/jobs')
    jobs = []
    for i, (prefix, name) in enumerate(rc.JOBS.items(), 1):
        steps = [dict(**ok, name=title, number=n) for n, (key, title) in enumerate(rc.STEPS.items(), 1)
                 if key.rstrip('0123456789') == prefix]
        jobs.append(dict(**ok, name=name, id=i, run_id=9, steps=steps))
    files = [dict(name=name, id=i, url=f'{rc.API}/artifacts/{i}', digest='sha256:' + str(i)*64,
                  size_in_bytes=10, expired=False, expires_at='2027-01-01T00:00:00Z',
                  workflow_run=dict(id=9, head_sha=SHA, head_branch='main', repository_id=1429561500,
                                    head_repository_id=1429561500))
             for i, name in enumerate(('quorivio-docker-images-'+SHA, 'quorivio-live-manuals-'+SHA,
                                       'dr-rehearsal-ci-only'), 1)]
    return dict(commit=SHA, run=run, jobs=jobs, artifacts=files)


class Candidate(unittest.TestCase):
    def test_exact_actions_contract(self):
        report = rc.collect(SHA, sample())
        self.assertFalse(report['certifies_release'])
        self.assertEqual(len(report['gates']), 17)
        self.assertEqual(sum(map(len, rc.FACETS.values())), 50)
        self.assertEqual(set(report['checks']), set().union(*rc.CHECKS.values(), *rc.SUBGATES.values()))
        self.assertEqual(report['required_jobs'], 14)
        self.assertEqual(len(report['artifacts']), 3)

    def test_reject_incomplete_or_cross_revision(self):
        for mutate in [
            lambda d: d['run'].update(event='pull_request'),
            lambda d: d['run'].update(head_sha='b'*40),
            lambda d: d['run'].update(head_branch='other'),
            lambda d: d['jobs'].pop(),
            lambda d: d['jobs'][0].update(run_id=11),
            lambda d: d['jobs'][0]['steps'].pop(),
            lambda d: d['jobs'][0]['steps'][0].update(conclusion='skipped'),
            lambda d: d['jobs'][-1].update(conclusion='cancelled'),
            lambda d: d['jobs'].append(dict(d['jobs'][0], id=88, name='publish')),
            lambda d: d['artifacts'][0].update(expired=True),
            lambda d: d['artifacts'][1]['workflow_run'].update(head_sha='b'*40),
            lambda d: d['artifacts'].append(d['artifacts'][2]),
            lambda d: d['artifacts'][2].update(digest='bad'),
        ]:
            with self.subTest(case=mutate.__code__.co_firstlineno):
                data = sample()
                mutate(data)
                with self.assertRaises(ValueError):
                    rc.collect(SHA, data)

    def test_all_facets_import_without_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/SHA
            source.mkdir()
            for gate, facets in rc.FACETS.items():
                for facet in facets:
                    (source/f'{gate}_{facet}.txt').write_text('fixture '+gate+facet)
            out = Path(tmp)/'packet'
            rc.write_dossier(rc.collect(SHA, sample()), out, source)
            result = verify_packet(out, expected_commit=SHA)
            self.assertEqual(result['verified_reviews'], 0)
            self.assertFalse(result['packet_valid'])
            self.assertEqual(len(list((out/'attachments').iterdir())), 50)
            for review in json.loads((out/'reviews.json').read_text())['reviews']:
                self.assertEqual(review['independent_reviewer'], '')
                self.assertFalse(review['independent_approval'])
                self.assertEqual(review['outcome'], 'pending')
            with self.assertRaises(FileExistsError):
                rc.write_dossier(rc.collect(SHA, sample()), out)

    def test_reject_unsafe_and_reused_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/SHA
            source.mkdir()
            out = Path(tmp)/'packet'
            a = source/'A1_touch-device.md'
            b = source/'A2_physical-touch.txt'
            a.write_text('fixture')
            b.symlink_to(a)
            for attempt in range(2):
                with self.assertRaises(ValueError):
                    rc.write_dossier(rc.collect(SHA, sample()), out, source)
                self.assertFalse(out.exists())
                if not attempt:
                    b.unlink()
                    b.write_bytes(a.read_bytes())
