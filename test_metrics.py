import unittest
from metrics import calculate_pass_rate, normalize_branch_name


class TestMetrics(unittest.TestCase):
  def test_pass_rate_standard(self):
    self.assertEqual(calculate_pass_rate(18, 20), 90.0)

  def test_pass_rate_invalid_total(self):
    with self.assertRaises(ValueError):
      calculate_pass_rate(1, 0)

  def test_pass_rate_out_of_bounds(self):
    with self.assertRaises(ValueError):
      calculate_pass_rate(25, 20)

   def test_normalize_branch_name(self):
     self.assertEqual(normalize_branch_name(" Feature Login Fix "), "feature-login-fix")

if __name__ == "__main__":
    unittest.main()
