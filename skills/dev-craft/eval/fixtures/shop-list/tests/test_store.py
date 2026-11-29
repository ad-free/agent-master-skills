import unittest

from shop import store
from shop.errors import NotFound


class StoreTest(unittest.TestCase):
    def test_get_product(self):
        self.assertEqual(store.get_product(1)["name"], "Safety helmet")

    def test_missing_order(self):
        with self.assertRaises(NotFound):
            store.get_order(99)


if __name__ == "__main__":
    unittest.main()
