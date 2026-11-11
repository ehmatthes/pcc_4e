requested_toppings = ["mushrooms", "green peppers", "extra cheese"]

for topping in requested_toppings:
    if topping == "green peppers":
        print("Sorry, we're out of green peppers right now.")
    else:
        print(f"Adding {topping}.")

print("\nFinished making your pizza!")
