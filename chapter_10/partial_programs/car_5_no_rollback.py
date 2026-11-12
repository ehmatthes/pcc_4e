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

my_new_car = Car("Audi", "A5", 2027)
my_new_car.show_descriptive_name()

my_new_car.update_odometer(23)
my_new_car.read_odometer()
