---
hide:
  - footer
title: "Solutions: Chapter 4"
---

# Solutions - Chapter 4

---

## 4-1: Pizzas

Think of at least three of your favorite kinds of pizza. Store these pizza names in a list, and then use a `for` loop to print the name of each pizza.

- Modify your `for` loop to print a sentence using the name of the pizza, instead of just printing the name. For each pizza, you should have one line of output containing a short statement such as *I like pepperoni pizza.*
- Add a line at the end of your program, outside the `for` loop, that states how much you like pizza. The output should consist of three or more lines about the kinds of pizza you like, followed by one additional sentence, such as *I really love pizza!*

```python title="pizzas.py"
favorite_pizzas = ["pepperoni", "hawaiian", "veggie"]

# Print the names of all the pizzas.
for pizza in favorite_pizzas:
    print(pizza)

print("\n")

# Print a sentence about each pizza.
for pizza in favorite_pizzas:
    print(f"I really love {pizza} pizza!")

print("\nI really love pizza!")
```

```title="Output:"
pepperoni
hawaiian
veggie


I really love pepperoni pizza!
I really love hawaiian pizza!
I really love veggie pizza!

I really love pizza!
```

## 4-2: Animals

Think of at least three different animals that share a common characteristic. Store the names of these animals in a list, and then use a `for` loop to print out the name of each animal.

- Modify your program to print a statement about each animal, such as *A dog would make a great pet.*
- Add a line at the end of your program stating what these animals have in common. You could print a sentence such as *Any of these animals would make a great pet!*

```python title="animals.py"
animals = ["spider monkey", "lemur", "giraffe"]

# Print each animal.
for animal in animals:
    print(animal)

# Print a statement about each animal.
print("\n")
for animal in animals:
    print(f"A {animal} has a long tail.")

print("\nAll of these animals have long tails.")
```

```title="Output:"
spider monkey
lemur
giraffe

A spider monkey has a long tail.
A lemur has a long tail.
A giraffe has a long tail.

All of these animals have long tails.
```

## 4-3 Counting to 20

Use a for loop to print the numbers from 1 to 20, inclusive.

```python title=""

```

```title="Output:"

```

4-4 One Million: Make a list of the numbers from one to one million, and then
use a for loop to print the numbers. (If the output is taking too long, stop it
by pressing ctrl-C or by closing the output window.)
4-5 Summing a Million: Make a list of the numbers from one to one million,
and then use min() and max() to make sure your list actually starts at one
and ends at one million. Also, use the sum() function to see how quickly
Python can add a million numbers.
4-6 Odd Numbers: Use the third argument of the range() function to make a list
of the odd numbers from 1 to 20. Use a for loop to print each number.
4-7 Threes: Make a list of the multiples of 3, from 3 to 30. Use a for loop to
print the numbers in your list.
4-8 Cubes: A number raised to the third power is called a cube. For example,
the cube of 2 is written as 2**3 in Python. Make a list of the first 10 cubes
(that is, the cube of each integer from 1 through 10), and use a for loop to
print the value of each cube.
4-9 Cube Comprehension: Use a list comprehension to generate a list of the
first 10 cubes.
4-10 Slices Using one of the programs you wrote in this chapter, add several
lines to the end of the program that do the following:
•
Print the message The first three items in the list are:. Then use a slice
to print the first three items from your program’s list.
•
Print the message Three items from the middle of the list are:. Then
use a slice to print three items from the middle of the list.
•
Print the message The last three items in the list are:. Then use a slice
to print the last three items in the list.
4-11 My Pizzas, Your Pizzas: Start with your program from Exercise 4-1. Make a
copy of the list of pizzas, and call it friend_pizzas. Then do the following:
•
Add a new pizza to the original list.
•
Add a different pizza to the list friend_pizzas.
•
Prove that you have two separate lists. Print the message My favorite
pizzas are:, and then use a for loop to print the first list. Print the
message My friend’s favorite pizzas are:, and then use a for loop
to print the second list. Make sure each new pizza is stored in the
appropriate list.
4-12 More Loops: All versions of foods.py in this section have avoided using
for loops when printing, to save space. Choose a version of foods.py,
and write two for loops to print each list of foods.
4-13 Buffet: A buffet-style restaurant offers only five basic foods. Think of five
simple foods and store them in a tuple.
•
Use a for loop to print each food the restaurant offers.
•
Try to modify one of the items, and make sure Python rejects the
change.
The restaurant changes its menu, replacing two of the items with
different foods. Add a line that rewrites the tuple, and then use a for
loop to print each of the items on the updated menu.