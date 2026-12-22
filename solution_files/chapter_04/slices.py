favorite_pizzas = ["pepperoni", "hawaiian", "veggie", "super supreme",
        "double cheese", "chicken bacon ranch"]

# Print the names of all the pizzas.
for pizza in favorite_pizzas:
    print(pizza)

print("\n")

# Print a sentence about each pizza.
for pizza in favorite_pizzas:
    print(f"I really love {pizza} pizza!")

print("\nI really love pizza!")

# Slices
print("\nThe first three items in the list are:")
for pizza in favorite_pizzas[:3]:
    print(f"- {pizza}")

print("\nThree items from the middle of the list are:")
for pizza in favorite_pizzas[2:5]:
    print(f"- {pizza}")

print("\nThe last three items in the list are:")
for pizza in favorite_pizzas[-3:]:
    print(f"- {pizza}")
