class Car:
    """A class that represents a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def show_descriptive_name(self):
        """Print a neatly formatted descriptive name."""
        print(f"{self.year} {self.make} {self.model}")

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer} miles on it.")

    def update_odometer(self, mileage):
        """Set the odometer to the given value."""
        if mileage >= self.odometer:
            self.odometer = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer."""
        self.odometer += miles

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

my_leaf = ElectricCar("Nissan", "Leaf", 2027)
my_leaf.show_descriptive_name()
my_leaf.read_odometer()
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
