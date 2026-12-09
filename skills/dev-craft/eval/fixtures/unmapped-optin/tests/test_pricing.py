import unittest

from disc.pricing import discount_pct, final_price


class PricingTest(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(discount_pct(10), 10)

    def test_cap(self):
        self.assertEqual(discount_pct(70), 50)

    def test_final_price(self):
        self.assertEqual(final_price(1000, 20), 800)


if __name__ == "__main__":
    unittest.main()
