import json
import unittest
from sim.fabric import check, discover, pack, GOAL


class FabricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = discover()

    def test_roundtrip(self):
        self.assertTrue(check(json.loads(json.dumps(self.cfg))))
        self.assertLess(pack(self.cfg), 2**50)

    def test_limits(self):
        self.assertIsNone(discover(budget=4))
        with self.assertRaises(ValueError):
            discover(budget=7)

    def test_invalid(self):
        for change in [dict(radius=0), dict(slots=[0]*5), dict(outputs=(0,1)),
                       dict(nodes=[(1,0,7),*self.cfg["nodes"][1:]])]:
            with self.assertRaises(ValueError):
                check(dict(self.cfg, **change))

    def test_pair(self):
        self.assertTrue(check(discover((102,136)), (102,136)))
