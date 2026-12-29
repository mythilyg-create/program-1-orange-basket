
class Orange:
    # Constructor to initialize Orange objects
    def __init__(self, color, weight):
        # TODO: Initialize color and weight
        pass

    # Method to display orange details
    def display(self):
        # TODO: Display orange color and weight
        pass


class Basket:
    # Constructor to initialize Basket objects
    def __init__(self):
        # TODO: Initialize an empty list of oranges
        pass

    # Method to add an orange to the basket
    def add_orange(self, orange):
        # TODO: Add orange to the basket
        pass

    # Method to display basket contents
    def display_basket(self):
        # TODO: Display all oranges in the basket
        pass

    # Method to calculate total weight
    def total_weight(self):
        # TODO: Calculate and display total weight
        pass


# Main program
orange1 = Orange("Red", 150)
orange2 = Orange("Green", 120)
orange3 = Orange("Orange", 180)

basket = Basket()

basket.add_orange(orange1)
basket.add_orange(orange2)
basket.add_orange(orange3)

basket.display_basket()
basket.total_weight()
