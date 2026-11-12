"""Resources for modeling electric cars."""

from cars import Car

class Battery:
    """A model of a battery for an electric car."""

    def __init__(self, size=50):
        """Initialize the battery's attributes."""
        self.size = size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.size == 50:
            range = 250
        elif self.size == 75:
            range = 300

        print(f"This car can go about {range} miles on a full charge.")

class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """Initialize attributes of electric cars."""
        super().__init__(make, model, year)
        self.battery = Battery()