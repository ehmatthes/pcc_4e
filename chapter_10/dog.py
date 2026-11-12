class Dog:
    """A class that simulates a dog."""

    def __init__(self, name, age):
        """Initialize dog attributes."""
        self.name = name
        self.age = age

    def speak(self):
        """Bark, as a way of introduction."""
        print(f"Woof! My name is {self.name}. Woof!")

    def describe_dog(self):
        """Describe an individual dog."""
        print(f"{self.name} is {self.age} years old.")

    def roll_over(self):
        """Simulate rolling over."""
        print(f"{self.name} rolled over!")

my_dog = Dog("Willie", 8)
my_dog.describe_dog()
my_dog.speak()
my_dog.roll_over()
