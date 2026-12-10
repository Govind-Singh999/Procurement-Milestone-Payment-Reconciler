import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'currency': 'USD', 'milestones': [{'id': 'm1', 'amount_minor': 500}, {'id': 'm2', 'amount_minor': 200}], 'payments': [{'id': 'p1', 'milestone': 'm1', 'amount_minor': 300}, {'id': 'p2', 'milestone': 'm3', 'amount_minor': 40}]}), {'currency': 'USD', 'planned_minor': 700, 'allocated_minor': 300, 'unallocated_minor': 40, 'balances_minor': {'m1': 200, 'm2': 200}})
    def test_valid_1(self):
        self.assertEqual(run({'currency': 'USD', 'milestones': [], 'payments': []}), {'currency': 'USD', 'planned_minor': 0, 'allocated_minor': 0, 'unallocated_minor': 0, 'balances_minor': {}})
    def test_valid_2(self):
        self.assertEqual(run({'currency': 'USD', 'milestones': [{'id': 'a', 'amount_minor': 10}], 'payments': [{'id': 'p', 'milestone': 'a', 'amount_minor': 12}]}), {'currency': 'USD', 'planned_minor': 10, 'allocated_minor': 12, 'unallocated_minor': 0, 'balances_minor': {'a': -2}})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'currency': 'usd', 'milestones': [], 'payments': []})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'currency': 'USD', 'milestones': [{'id': 'a', 'amount_minor': 1}, {'id': 'a', 'amount_minor': 2}], 'payments': []})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'currency': 'USD', 'milestones': [], 'payments': [{'id': 'p', 'milestone': 'm', 'amount_minor': -1}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
