import sys
import os
import unittest

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, binary_search, greedy_budget, read_products


class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_homepage(self):
        """Test that the homepage loads successfully"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"BulkUploadPrototype", response.data)


    def test_add_product_page(self):
        """Test that add product page loads successfully"""
        response = self.app.get('/add')
        self.assertEqual(response.status_code, 200)

    def test_binary_search(self):
        """Test binary search function"""
        products = ["apple", "banana", "carrot", "pear"]
        self.assertEqual(binary_search(products, "banana"), 1)
        self.assertEqual(binary_search(products, "pear"), 3)
        self.assertEqual(binary_search(products, "grape"), -1)

    def test_greedy_budget(self):
        """Test greedy budget algorithm"""
        products = [
            {"name": "item1", "price": 10},
            {"name": "item2", "price": 20},
            {"name": "item3", "price": 5}
        ]
        result = greedy_budget(products, 25)
        self.assertTrue(any(item['name'] == "item3" for item in result))

    def test_read_products(self):
        """Test reading CSV file"""
        filepath = os.path.join("uploads", "Test Products(Sheet1).csv")
        result = read_products(filepath)
        self.assertIsInstance(result, list)


if __name__ == "__main__":
    unittest.main()
