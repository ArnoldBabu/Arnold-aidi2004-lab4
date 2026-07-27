import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Arnold")
        self.assertIn("Arnold", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Arnold")
        self.assertIn("Arnold", result)

if __name__ == "__main__":
    unittest.main()