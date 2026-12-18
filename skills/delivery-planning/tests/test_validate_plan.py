import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_plan', ROOT/'scripts/validate_plan.py')
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT/'references/example-plan.json').read_text())

    def test_valid(self):
        self.assertEqual(MODULE.validate(self.plan), [])

    def test_uncovered(self):
        self.plan['requirements'].append('R-missing')
        self.assertTrue(MODULE.validate(self.plan))

    def test_missing_dep(self):
        self.plan['tasks'][1]['depends_on'] = ['unknown']
        self.assertTrue(MODULE.validate(self.plan))

    def test_cycle(self):
        self.plan['tasks'][0]['depends_on'] = ['reopen']
        self.assertTrue(MODULE.validate(self.plan))

    def test_duplicate_id(self):
        self.plan['tasks'].append(copy.deepcopy(self.plan['tasks'][0]))
        self.assertTrue(MODULE.validate(self.plan))

    def test_unordered_overlap(self):
        self.plan['tasks'][1]['depends_on'] = []
        self.plan['tasks'][1]['writes'] = ['SRC/STORAGE.PY']
        self.assertTrue(MODULE.validate(self.plan))

    def test_ordered_overlap(self):
        self.plan['tasks'][1]['writes'] = ['src/storage.py']
        self.assertEqual(MODULE.validate(self.plan), [])

    def test_transitive_overlap(self):
        mid = dict(id='middle', owner='qa', requirements=['R-save'], depends_on=['storage'],
                   writes=[], check='inspect', expected='valid')
        self.plan['tasks'].append(mid)
        self.plan['tasks'][1]['depends_on'] = ['middle']
        self.plan['tasks'][1]['writes'] = ['src/storage.py']
        self.assertEqual(MODULE.validate(self.plan), [])

    def test_invalid_path(self):
        for path in ('../outside', '/absolute', 'C:/absolute', 'a/*', 'a//b', 'a\\b'):
            with self.subTest(path=path):
                self.plan['tasks'][0]['writes'] = [path]
                self.assertTrue(MODULE.validate(self.plan))

    def test_missing_check(self):
        del self.plan['tasks'][0]['check']
        self.assertTrue(MODULE.validate(self.plan))

    def test_malformed(self):
        for value in (None, [], {'requirements': [{}]}, {'requirements':['x'],'tasks':[None]}):
            self.assertTrue(MODULE.validate(value))

if __name__ == '__main__':
    unittest.main()
