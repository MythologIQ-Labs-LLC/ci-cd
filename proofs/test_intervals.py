"""Finite constructed cross-check against independent unit-slot enumeration."""
import itertools
import unittest
from intervals import account


class IntervalTests(unittest.TestCase):
    def test_enumerated_rosters(self):
        spans = [(a, b) for a in range(4) for b in range(a + 1, 5)]
        for n in (1, 2, 3):
            for roster in itertools.product(spans, repeat=n):
                start = min(a for a, b in roster)
                end = max(b for a, b in roster)
                occupancy = [sum(a <= t < b for a, b in roster)
                             for t in range(start, end)]
                aggregate = sum(occupancy)
                union = sum(v > 0 for v in occupancy)
                expected = dict(aggregate=aggregate, union=union,
                                envelope=end - start, overlap_excess=aggregate - union,
                                uncovered=len(occupancy) - union, peak=max(occupancy))
                self.assertEqual(account(roster), expected)

    def test_invalid_rosters(self):
        for roster in ([], [(2, 1)], [(0, 0)], [(0, None)], [(False, 1)]):
            with self.subTest(roster=roster), self.assertRaises(ValueError):
                account(roster)


if __name__ == "__main__":
    unittest.main()
