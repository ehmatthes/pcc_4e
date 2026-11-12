class Car:
    """A class that represents a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year

    def show_descriptive_name(self):
        """Print a neatly formatted descriptive name."""
        print(f"{self.year} {self.make} {self.model}")

my_new_car = Car("Audi", "A5", 2027)
my_new_car.show_descriptive_name()
