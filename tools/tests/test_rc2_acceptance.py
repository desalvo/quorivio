"""Regression checks for the RC1 findings and the scope of owner approval."""
import unittest
import json
from pathlib import Path
import sys
import fitz

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from manual_structure import check_manual
from rc_external_evidence import FACETS, PACKAGE_VERSION
from rc_release_preflight import preflight


class CandidateReview(unittest.TestCase):
    def test_owner_decision_is_versioned_and_cannot_supply_external_results(self):
        report = preflight()
        decision = json.loads((ROOT / 'docs/validation/RC2_OWNER_REVIEW.json').read_text())
        self.assertEqual(decision['version'], '0.1.0-rc.2')
        self.assertIsNone(report['maintainer_review'])
        self.assertNotEqual(decision['version'], PACKAGE_VERSION)
        self.assertEqual(decision['decision'], 'approved')
        self.assertCountEqual(decision['reviews'], FACETS.keys())
        self.assertFalse(decision['external_measurements_attested'])
        self.assertFalse(report['external_evidence']['packet_valid'])
        self.assertFalse(report['release_candidate_ready'])

    def test_bundled_manuals_and_negative_controls(self):
        for role in ('admin', 'presenter', 'user'):
            for lang in ('it', 'en'):
                path = ROOT / f'docs/manuals/{role}-guide.{lang}.pdf'
                with self.subTest(path=path), fitz.open(path) as doc:
                    tags = check_manual(doc, lang, PACKAGE_VERSION)
                    self.assertGreater(tags['/Figure'], 3)
                    figure = next(i for i in range(1, doc.xref_length())
                                  if doc.xref_get_key(i, 'S')[1] == '/Figure')
                    heading = next(i for i in range(1, doc.xref_length())
                                   if doc.xref_get_key(i, 'S')[1] == '/H2')
                    doc.xref_set_key(heading, 'S', '/H3')
                    with self.assertRaisesRegex(ValueError, 'bookmarks'):
                        check_manual(doc, lang, PACKAGE_VERSION)
                    doc.xref_set_key(heading, 'S', '/H2')
                    doc.xref_set_key(figure, 'Alt', 'null')
                    with self.assertRaisesRegex(ValueError, 'alternative text'):
                        check_manual(doc, lang, PACKAGE_VERSION)
                    doc.xref_set_key(doc.pdf_catalog(), 'StructTreeRoot', 'null')
                    with self.assertRaisesRegex(ValueError, 'structure tree'):
                        check_manual(doc, lang, PACKAGE_VERSION)
