def make_pizza(*toppings):
    """Summarize the pizza we're about to make."""
    print("\nMaking a pizza with these toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza("pepperoni")
make_pizza("mushrooms", "green peppers", "extra cheese")
