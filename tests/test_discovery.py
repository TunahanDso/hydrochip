import unittest
from sim.discovery import Node, Result, Genome, search, verify, learn
from sim.demo import run


class DiscoveryTests(unittest.TestCase):
    def test_all_boolean_goals(self):
        for goal in range(16):
            with self.subTest(goal=goal):
                result = search(goal)
                self.assertIsNotNone(result)
                self.assertTrue(verify(result))

    def test_bound(self):
        self.assertIsNone(search(6, max_nodes=3))

    def test_bad_genome(self):
        with self.assertRaises(ValueError):
            search(9, macros=(Genome("bad", 6, ()),))

    def test_bad_circuit(self):
        self.assertFalse(verify(Result(6, (Node(6, "NAND", 10, 12),), 0, 0)))

    def test_discover_and_transfer(self):
        data = run()
        self.assertEqual(data["xor_discovery"]["abstract_nodes"], 4)
        self.assertLess(data["xnor_warm"]["abstract_nodes"], data["xnor_cold"]["abstract_nodes"])
        self.assertLess(data["xnor_warm"]["expanded"], data["xnor_cold"]["expanded"])

    def test_invalid_goal(self):
        with self.assertRaises(ValueError):
            search(16)


if __name__ == "__main__":
    unittest.main()
