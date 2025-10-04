from django.test import TestCase

# Create your tests here.
from .rectangle import Rectangle

class RectangleTest(TestCase):
    def test_iteration_order(self):
        rect = Rectangle(10, 5)
        values = list(rect)
        self.assertEqual(values, [{"length": 10}, {"width": 5}])
