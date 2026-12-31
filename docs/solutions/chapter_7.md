---
hide:
  - footer
title: "Solutions: Chapter 7"
---

# Solutions - Chapter 7

---

## 7-1: Rental Car

Write a program that asks the user what kind of rental car they’d like. Print a message about that car, such as *Let me see if I can find you a Subaru.*

```python title="rental_car.py"
car = input("What kind of car would you like? ")

print(f"Let me see if I can find you a {car.title()}.")
```

```title="Output:"
What kind of car would you like? Toyota Tacoma
Let me see if I can find you a Toyota Tacoma.
```

## 7-2: Restaurant Seating

Write a program that asks the user how many people are in their dinner group. If the answer is more than eight, print a message saying they’ll have to wait for a table. Otherwise, report that their table is ready.

```python title="restaurant_seating.py"
party_size = input("How many people are in your dinner party tonight? ")
party_size = int(party_size)

if party_size > 8:
    print("I'm sorry, you'll have to wait for a table.")
else:
    print("Your table is ready.")
```

```title="Output:"
How many people are in your dinner party tonight? 5
Your table is ready.
```

## 7-3: Multiples of Ten

Ask the user for a number, and then report whether the number is a multiple of 10.

```python title="multiples_of_ten.py"
number = input("Give me a number, please: ")
number = int(number)

if number % 10 == 0:
    print(f"{number} is a multiple of 10.")
else:
    print(f"{number} is not a multiple of 10.")
```

```title="Output:"
Give me a number, please: 27
27 is not a multiple of 10.
```

Or:

```title="Output:"
Give me a number, please: 80
80 is a multiple of 10.
```

## 7-4: Pizza Toppings

Write a loop that prompts the user to enter a series of pizza toppings until they enter a quit value. As they enter each topping, print a message saying you’ll add that topping to their pizza.

```python title="pizza_toppings.py"
```

```title="Output:"
```

## 7-5: Movie Tickets

A movie theater charges different ticket prices depending on a person’s age. If a person is under the age of 3, the ticket is free; if they’re between 3 and 12, the ticket is $10; and if they’re over 12, the ticket is $15. Write a loop in which you ask users their age and tell them the cost of their movie ticket.

```python title="movie_tickets.py"
```

```title="Output:"
```

## 7-6: Three Exits

Write different versions of either Exercise 7-4 or 7-5 that do each of the following at least once:

- Use a conditional test in the `while` statement to stop the loop.
- Use an active variable to control how long the loop runs.
- Use a `break` statement to exit the loop when the user enters a quit value.

```python title="three_exits.py"
```

```title="Output:"
```

## 7-7: Infinity

Write a loop that never ends, and run it. (To end the loop, press `Ctrl-C` or close the window displaying the output.)

```python title="infinity.py"
```

```title="Output:"
```

## 7-8: Deli

Make a list called `sandwich_orders` and fill it with the names of various sandwiches. Then make an empty list called `finished_sandwiches`. Loop through the list of sandwich orders and print a message for each order, such as *I made your tuna sandwich.* As each sandwich is made, move it to the list of finished sandwiches. After all the sandwiches have been made, print a message listing each sandwich that was made.

```python title="deli.py"
```

```title="Output:"
```

## 7-9: No Pastrami

Using the list `sandwich_orders` from Exercise 7-8, make sure the sandwich `"pastrami"` appears in the list at least three times. Add code near the beginning of your program to print a message saying the deli has run out of pastrami, and then use a `while` loop to remove all occurrences of `"pastrami"` from `sandwich_orders`. Make sure no pastrami sandwiches end up in `finished_sandwiches`.

```python title="no_pastrami.py"
```

```title="Output:"
```

## 7-10: Dream Vacation

Write a program that polls users about their dream vacation. Write a prompt similar to *If you could visit one place in the world, where would you go?* Include a block of code that prints the results of the poll.

```python title="dream_vacation.py"
```

```title="Output:"
```
