class Dog:
    """A class that simulates a dog."""

    def __init__(self, name):
        """Initialize dog attributes."""
        self.name = name

    def speak(self):
        """Bark, as a way of introduction."""
        print(f"Woof! My name is {self.name}. Woof!")

my_dog = Dog("Willie")
my_dog.speak()

your_dog = Dog("Lucy")
your_dog.speak()
