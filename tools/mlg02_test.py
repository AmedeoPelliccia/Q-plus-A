"""Check MLG-02 on temporary copies. Run from a patched Q-plus-A root.

    python3 -B tools/mlg02_test.py
    python3 -B tools/mlg02_test.py --previous /path/to/original_engine.py

The second form runs the original generator in a private fixture as well.
"""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / 'complete_PBS-053-200.py'
OLD = 'ICD-EWTW-532003-057'
PREVIOUS = None


def digest(root):
    return {p.relative_to(root): hashlib.sha256(p.read_bytes()).digest() if p.is_file() else None
            for p in root.rglob('*')}


class NeutralMLG(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        source, = (ROOT / '01_OPTIONS_ARCHITECTURE').rglob('eWTW-PBS-053-000_Fuselage-Wide-Tube')
        self.root = Path(tmp.name) / source.name
        shutil.copytree(source, self.root)
        self.section, = self.root.glob('eWTW-PBS-053-200-000_*')
        self.station = self.folder('030') / 'station.yaml'

    def folder(self, suffix):
        path, = self.section.glob('eWTW-PBS-053-200-' + suffix + '_*')
        return path

    def execute(self, *args, engine=ENGINE, expected=0):
        proc = subprocess.run([sys.executable, '-B', str(engine), '--root', str(self.root), *args],
                              cwd=self.root, capture_output=True, text=True)
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        return proc.stdout

    def test_initial_pass_and_rerun(self):
        doc = yaml.safe_load(self.station.read_text())
        previous = doc['station'].setdefault('interfaces', [])
        previous.append({'icd': 'ICD-TEST-UNRELATED', 'space': 'taxonomy', 'counterpart': '021'})
        self.station.write_text(yaml.safe_dump(doc, sort_keys=False))
        before = digest(self.root)
        self.assertIn('[PLAN]', self.execute())
        self.assertEqual(before, digest(self.root))
        self.assertIn('[APPLIED]', self.execute('--apply'))
        for code, topic in [('010', 'LUG'), ('020', 'WVP'), ('030', 'MLG')]:
            page = (self.folder(code) / 'README.md').read_text()
            self.assertIn('KNOT-EWTW-' + topic + '-001', page)
        page = (self.folder('030') / 'README.md').read_text()
        self.assertIn('wing (057)', page)
        self.assertIn('fuselage (053)', page)
        self.assertNotIn('MLG trunnion support is wing structure', page)
        interfaces = yaml.safe_load(self.station.read_text())['station']['interfaces']
        ids = [e['icd'] for e in interfaces]
        self.assertNotIn(OLD, ids)
        for required in ('ICD-EWTW-532003-032', 'ICD-EWTW-532003-536009'):
            self.assertEqual(ids.count(required), 1)
        for entry in previous:
            self.assertIn(entry, interfaces)
        after = digest(self.root)
        self.execute('--apply')
        self.assertEqual(after, digest(self.root))

    def test_invalid_station_aborts_before_any_write(self):
        for value in (['invalid'], 'invalid'):
            with self.subTest(value=value):
                self.station.write_text(yaml.safe_dump({'station': value}))
                before = digest(self.root)
                self.assertIn('STATION-INVALID', self.execute('--apply', expected=3))
                self.assertEqual(before, digest(self.root))

    def test_prior_allocation_blocks_without_writes(self):
        if PREVIOUS is not None:
            self.execute('--apply', engine=PREVIOUS)
        else:
            doc = yaml.safe_load(self.station.read_text())
            doc['station'].setdefault('interfaces', []).append(
                {'icd': OLD, 'space': 'taxonomy', 'counterpart': '057'})
            self.station.write_text(yaml.safe_dump(doc, sort_keys=False))
        self.assertIn(OLD, self.station.read_text())
        before = digest(self.root)
        for args in [(), ('--apply',)]:
            out = self.execute(*args, expected=3)
            self.assertIn('MLG-REVIEW', out)
            self.assertIn(OLD, out)
            self.assertEqual(before, digest(self.root))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous', type=Path)
    opt = parser.parse_args()
    PREVIOUS = opt.previous.resolve() if opt.previous else None
    unittest.main(argv=[sys.argv[0]], verbosity=2)
