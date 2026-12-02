"""Unit tests for risk classification."""

import unittest
from app import classify_risk


class TestRiskClassification(unittest.TestCase):
    """Test cybersecurity risk classification."""

    def test_high_risk(self):
        """Check high risk classification."""
        self.assertEqual(classify_risk(85), "High")

    def test_medium_risk(self):
        """Check medium risk classification."""
        self.assertEqual(classify_risk(50), "Medium")

    def test_low_risk(self):
        """Check low risk classification."""
        self.assertEqual(classify_risk(20), "Low")

    def test_invalid_score(self):
        """Check invalid input handling."""
        with self.assertRaises(ValueError):
            classify_risk(110)


if __name__ == "__main__":
    unittest.main()