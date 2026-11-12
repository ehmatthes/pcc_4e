def describe_pet(animal_type, pet_name):
    """Compose a message describing a pet."""
    message = f"\nYou have a {animal_type}."
    message += f"\nYour pet's name is {pet_name}."
    return message

print("Please tell us about your pets!")
while True:
    animal = input("\nWhat kind of animal do you have? ")
    name = input("What's your pet's name? ")
    message = describe_pet(animal, name)
    print(message)
