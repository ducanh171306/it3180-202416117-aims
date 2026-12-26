import unittest
from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc as DVD


class TestCart(unittest.TestCase):
    def test_add_dvd_until_full(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DVD(f"DVD {i}", 10.0)))
        # Đĩa thứ 21 phải bị từ chối
        self.assertFalse(cart.add_dvd(DVD("DVD 21", 10.0)))


if __name__ == "__main__":
    unittest.main()