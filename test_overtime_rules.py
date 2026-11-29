import unittest
from overtime_rules import calc_flsa_weekly, calc_california_day, calc_weighted_overtime


class TestOvertimeRules(unittest.TestCase):
    def test_flsa_45_hours(self):
        r = calc_flsa_weekly(20.0, 45.0)
        self.assertEqual(r["regular_pay"], 800.0)
        self.assertEqual(r["overtime_pay"], 150.0)
        self.assertEqual(r["gross_pay"], 950.0)

    def test_california_14_hours(self):
        r = calc_california_day(30.0, 14.0)
        self.assertEqual(r["regular_hours"], 8.0)
        self.assertEqual(r["ot_1_5x_hours"], 4.0)
        self.assertEqual(r["ot_2_0x_hours"], 2.0)
        self.assertEqual(r["gross_pay"], 540.0)

    def test_weighted_two_rates(self):
        r = calc_weighted_overtime([(30, 20.0), (20, 30.0)])
        self.assertEqual(r["blended_rate"], 24.0)
        self.assertEqual(r["overtime_hours"], 10.0)
        self.assertEqual(r["overtime_premium"], 120.0)
        self.assertEqual(r["gross_pay"], 1320.0)


if __name__ == "__main__":
    unittest.main()
