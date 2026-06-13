import unittest

from record_Merge import merge_sorted_lists, build_list, to_list

class TestMergeSortedLists(unittest.TestCase):

    # ── regular cases ─────────────────────────────────────

    def test_r1_equal_length_distinct_ssns(self):
        """Both lists same length, no duplicate SSNs."""
        l1 = build_list([
            ("100-00-0001", 45, "Alice Brown"),
            ("100-00-0003", 60, "Carol Davis"),
        ])
        l2 = build_list([
            ("100-00-0002", 32, "Bob Evans"),
            ("100-00-0004", 55, "Dan Foster"),
        ])
        merged = merge_sorted_lists(l1, l2)
        self.assertEqual(
            to_list(merged),
            ["100-00-0001", "100-00-0002",
             "100-00-0003", "100-00-0004"],
        )

    def test_r2_different_lengths(self):
        """Lists of unequal length — all records preserved."""
        l1 = build_list([
            ("200-00-0001", 29, "Eva Green"),
            ("200-00-0002", 41, "Frank Hill"),
            ("200-00-0005", 38, "Grace Ivy"),
        ])
        l2 = build_list([
            ("200-00-0003", 52, "Henry Jones"),
        ])
        merged = merge_sorted_lists(l1, l2)
        self.assertEqual(
            to_list(merged),
            ["200-00-0001", "200-00-0002",
             "200-00-0003", "200-00-0005"],
        )

    def test_r3_duplicate_ssn_in_both_lists(self):
        """Same SSN present in both systems — keep both records."""
        l1 = build_list([
            ("300-00-0001", 67, "Iris King"),
            ("300-00-0002", 44, "Jack Lane"),
        ])
        l2 = build_list([
            ("300-00-0001", 67, "Iris King"),   # duplicate
            ("300-00-0003", 30, "Karen Moon"),
        ])
        merged = merge_sorted_lists(l1, l2)
        ssns = to_list(merged)
        self.assertEqual(ssns.count("300-00-0001"), 2)
        self.assertEqual(ssns, sorted(ssns))

    # ── edge cases ────────────────────────────────────────

    def test_e1_first_list_empty(self):
        """l1 is None — should return l2 as-is."""
        l2 = build_list([
            ("400-00-0001", 25, "Leo Nash"),
            ("400-00-0002", 38, "Mia Owen"),
        ])
        merged = merge_sorted_lists(None, l2)
        self.assertEqual(
            to_list(merged),
            ["400-00-0001", "400-00-0002"],
        )

    def test_e2_both_lists_empty(self):
        """Both inputs are None — result must be None."""
        merged = merge_sorted_lists(None, None)
        self.assertIsNone(merged)

    def test_e3_single_node_list(self):
        """One list has exactly one node; it must land correctly."""
        l1 = build_list([("500-00-0002", 50, "Nina Park")])
        l2 = build_list([
            ("500-00-0001", 33, "Owen Quinn"),
            ("500-00-0003", 48, "Paula Reed"),
            ("500-00-0004", 61, "Sam Stone"),
        ])
        merged = merge_sorted_lists(l1, l2)
        self.assertEqual(
            to_list(merged),
            ["500-00-0001", "500-00-0002",
             "500-00-0003", "500-00-0004"],
        )


if __name__ == "__main__":
    unittest.main()