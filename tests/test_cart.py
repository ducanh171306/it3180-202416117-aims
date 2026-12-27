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

    def test_discounted_total(self):
        cart = Cart()
        cart.add_dvd(DVD("Test DVD", cost=100.0))
        self.assertAlmostEqual(cart.discounted_total(20), 80.0)
        with self.assertRaises(ValueError):
            cart.discounted_total(150)

    def test_sort_by_title(self):
        cart = Cart()
        cart.add_dvd(DVD("Star Wars", cost=24.95))
        cart.add_dvd(DVD("Aladdin", cost=18.99))
        cart.add_dvd(DVD("The Lion King", cost=19.95))
        cart.sort_by_title()
        self.assertEqual(
            [d.title for d in cart.items],
            ["Aladdin", "Star Wars", "The Lion King"],
        )

    def test_sort_by_cost(self):
        cart = Cart()
        cart.add_dvd(DVD("Aladdin", cost=18.99))
        cart.add_dvd(DVD("Star Wars", cost=24.95))
        cart.add_dvd(DVD("The Lion King", cost=19.95))
        cart.sort_by_cost()
        self.assertEqual(
            [d.title for d in cart.items],
            ["Star Wars", "The Lion King", "Aladdin"],
        )

if __name__ == "__main__":
    unittest.main()