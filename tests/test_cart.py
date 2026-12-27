import unittest
from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc as DVD


class TestCart(unittest.TestCase):
    """def test_add_dvd_until_full(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DVD(f"DVD {i}", 10.0)))
        # Đĩa thứ 21 phải bị từ chối
        self.assertFalse(cart.add_dvd(DVD("DVD 21", 10.0)))"""

    def test_discounted_total(self):
        cart = Cart()
        cart.add_dvd(DVD("Test DVD", cost=100.0))
        self.assertAlmostEqual(cart.discounted_total(20), 80.0)
        with self.assertRaises(ValueError):
            cart.discounted_total(150)

if __name__ == "__main__":
    unittest.main()