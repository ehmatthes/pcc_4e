def describe_pet(animal_type, pet_name):
    """Compose a message describing a pet."""
    message = f"\nYou have a {animal_type}."
    message += f"\nYour pet's name is {pet_name}."
    return message

print("Please tell us about your pets!")
print("Enter 'q' at any time to quit.")
while True:
    animal = input("\nWhat kind of animal do you have? ")
    if animal == "q":
        break

    name = input("What's your pet's name? ")
    if name == "q":
        break
    
    message = describe_pet(animal, name)
    print(message)
