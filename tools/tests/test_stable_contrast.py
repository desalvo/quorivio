"""Regression checks for gradient text that browser audits leave undecided."""
from pathlib import Path
import re
import unittest


def luminance(color):
    channels = [int(color[i:i+2], 16) / 255 for i in (0, 2, 4)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(k * v for k, v in zip((.2126, .7152, .0722), linear))


class StableContrast(unittest.TestCase):
    def test_primary_and_preview_controls(self):
        css = (Path(__file__).resolve().parents[2] / 'apps/web/src/style.css').read_text()
        for selector in ('.primary', '.rehearsal-launch-actions>button:nth-child(2)',
                         '.rehearsal-launch-actions>button:nth-child(3)'):
            with self.subTest(selector=selector):
                rule = re.search(r'(?:^|})\s*' + re.escape(selector) +
                                 r'\s*\{([^{}]*linear-gradient[^{}]*)}', css)
                self.assertIsNotNone(rule)
                self.assertRegex(rule[1], r'(?:^|;)\s*color:\s*(white|#fff(?:fff)?)\s*(;|$)')
                gradient = re.search(r'linear-gradient\(([^)]*)\)', rule[1])
                stops = re.findall(r'#([\da-fA-F]{6})\b', gradient[1])
                self.assertEqual(len(stops), 2)
                for stop in stops:
                    self.assertGreaterEqual(1.05 / (luminance(stop) + .05), 4.5)
