"""Schedule-specific expected dispositions for the constructed experiment."""
import unittest
from input_binding import experiment


class BindingTests(unittest.TestCase):
    def test_schedule_outcomes(self):
        # Each tuple is (accepted, misbound, stale_live).
        expected = {
            'stable': [(1, 0, 0), (1, 0, 0), (1, 0, 0)],
            'before-read': [(1, 1, 0), (0, 0, 0), (1, 0, 1)],
            'aba': [(1, 1, 1), (1, 1, 1), (1, 0, 0)],
            'after-read': [(1, 0, 1), (0, 0, 0), (1, 0, 1)],
            'after-check': [(1, 0, 1), (1, 0, 1), (1, 0, 1)],
        }
        rows = experiment()
        self.assertEqual(len(rows), 15)
        for schedule, outcomes in expected.items():
            selected = [r for r in rows if r['schedule'] == schedule]
            self.assertEqual([r['policy'] for r in selected],
                             ['pre-only', 'pre-post', 'snapshot'])
            self.assertEqual([(r['accepted'], r['misbound'], r['stale_live'])
                              for r in selected], outcomes)
        for row in rows:
            if row['policy'] == 'snapshot':
                self.assertEqual(row['key'], row['consumed_key'])


if __name__ == '__main__':
    unittest.main()
