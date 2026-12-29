
import unittest
from io import StringIO
from contextlib import redirect_stdout

from starter_code import Orange, Basket


class TestOrangeBasket(unittest.TestCase):

    def test_orange_initialization(self):
        orange = Orange("Red", 150)

        self.assertEqual(orange.color, "Red")
        self.assertEqual(orange.weight, 150)

    def test_basket_initialization(self):
        basket = Basket()

        self.assertEqual(len(basket.oranges), 0)

    def test_add_orange(self):
        basket = Basket()
        orange = Orange("Green", 120)

        basket.add_orange(orange)

        self.assertEqual(len(basket.oranges), 1)
        self.assertIs(basket.oranges[0], orange)

    def test_add_multiple_oranges(self):
        basket = Basket()

        basket.add_orange(Orange("Red", 150))
        basket.add_orange(Orange("Green", 120))
        basket.add_orange(Orange("Orange", 180))

        self.assertEqual(len(basket.oranges), 3)

    def test_display_orange(self):
        orange = Orange("Red", 150)

        output = StringIO()
        with redirect_stdout(output):
            orange.display()

        self.assertIn("Red", output.getvalue())
        self.assertIn("150", output.getvalue())

    def test_display_basket(self):
        basket = Basket()
        basket.add_orange(Orange("Red", 150))

        output = StringIO()
        with redirect_stdout(output):
            basket.display_basket()

        self.assertIn("Basket Contents:", output.getvalue())
        self.assertIn("Red", output.getvalue())

    def test_total_weight(self):
        basket = Basket()

        basket.add_orange(Orange("Red", 150))
        basket.add_orange(Orange("Green", 120))
        basket.add_orange(Orange("Orange", 180))

        output = StringIO()
        with redirect_stdout(output):
            basket.total_weight()

        self.assertIn("450", output.getvalue())

    def test_empty_basket_weight(self):
        basket = Basket()

        output = StringIO()
        with redirect_stdout(output):
            basket.total_weight()

        self.assertIn("0", output.getvalue())


if __name__ == "__main__":
    unittest.main()
