import unittest
from fantasy_core import calc_actual_withdrawal

class TestFantasyCalculations(unittest.TestCase):

    def test_valid_withdrawal(self):
        """Kiểm tra số token thực nhận sau khi trừ 10% phí khi rút 100 token."""
        result = calc_actual_withdrawal(100)
        self.assertEqual(result, 90.0)

    def test_negative_withdrawal_raises_error(self):
        """Kiểm tra hệ thống ném ra ngoại lệ ValueError khi nhập số âm."""
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(-50)

    def test_zero_withdrawal_raises_error(self):
        """Kiểm tra hệ thống ném ra ngoại lệ ValueError khi nhập số bằng 0."""
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(0)

if __name__ == "__main__":
    unittest.main()