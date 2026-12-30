---
hide:
  - footer
title: "Solutions: Chapter 6"
---

# Solutions - Chapter 6

---

## 6-1: Person

Use a dictionary to store information about a person you know. Store their name, age, and the city in which they live. You should have keys such as `name`, `age`, and `city`. Print each piece of information stored in your dictionary.

```python title="person.py"
person = {
    "first_name": "eric",
    "last_name": "matthes",
    "age": 43,
    "city": "sitka",
}

print(person["first_name"])
print(person["last_name"])
print(person["age"])
print(person["city"])
```

```title="Output:"
eric
matthes
43
sitka
```

## 6-2: Favorite Numbers

Use a dictionary to store people’s favorite numbers. Think of five names, and use them as keys in your dictionary. Think of a favorite number for each person and store each as a value in your dictionary. Print each person’s name and their favorite number. To make it more interesting, poll a few friends and get some actual data for your program.

```python title="favorite_numbers.py"
favorite_numbers = {
    "mandy": 42,
    "micah": 23,
    "gus": 7,
    "hank": 1_000_000,
    "maggie": 0,
    }

num = favorite_numbers["mandy"]
print(f"Mandy's favorite number is {num}.")

num = favorite_numbers["micah"]
print(f"Micah's favorite number is {num}.")

num = favorite_numbers["gus"]
print(f"Gus's favorite number is {num}.")

num = favorite_numbers["hank"]
print(f"Hank's favorite number is {num}.")

num = favorite_numbers["maggie"]
print(f"Maggie's favorite number is {num}.")
```

```title="Output:"
Mandy's favorite number is 42.
Micah's favorite number is 23.
Gus's favorite number is 7.
Hank's favorite number is 1000000.
Maggie's favorite number is 0.
```

## 6-3: Glossary

A Python dictionary can be used to model an actual dictionary. However, to avoid confusion, let’s call it a glossary.

- Think of five programming words you’ve learned about in the previous chapters. Use these words as the keys in your glossary, and store their meanings as values.
- Print each word and its meaning as neatly formatted output. You might print the word followed by a colon and then its meaning, or print the word on one line and then print its meaning indented on a second line. Use the newline character (`\n`) to insert a blank line between each word-meaning pair in your output.

```python title="glossary.py"
glossary = {
    "string": "A series of characters.",
    "comment": "A note in a program that the Python interpreter ignores.",
    "list": "A collection of items in a particular order.",
    "loop": "Work through a collection of items, one at a time.",
    "dictionary": "A collection of key-value pairs.",
    }

word = "string"
print(f"\n{word.title()}: {glossary[word]}")

word = "comment"
print(f"\n{word.title()}: {glossary[word]}")

word = "list"
print(f"\n{word.title()}: {glossary[word]}")

word = "loop"
print(f"\n{word.title()}: {glossary[word]}")

word = "dictionary"
print(f"\n{word.title()}: {glossary[word]}")
```

```title="Output:"
String: A series of characters.

Comment: A note in a program that the Python interpreter ignores.

List: A collection of items in a particular order.

Loop: Work through a collection of items, one at a time.

Dictionary: A collection of key-value pairs.
```

## 6-4: Glossary 2

Now that you know how to loop through a dictionary, clean up the code from Exercise 6-3 by replacing your series of `print()` calls with a loop that runs through the dictionary’s keys and values. When you’re sure your loop works, add five more Python terms to your glossary. When you run your program again, these new words and meanings should automatically be included in the output.

```python title="glossary_2.py"
glossary = {
    "string": "A series of characters.",
    "comment": "A note in a program that the Python interpreter ignores.",
    "list": "A collection of items in a particular order.",
    "loop": "Work through a collection of items, one at a time.",
    "dictionary": "A collection of key-value pairs.",
    "key": "The first item in a key-value pair in a dictionary.",
    "value": "An item associated with a key in a dictionary.",
    "conditional test": "A comparison between two values.",
    "float": "A numerical value with a decimal component.",
    "boolean expression": "An expression that evaluates to True or False.",
    }

for word, definition in glossary.items():
    print(f"\n{word.title()}: {definition}")
```

```title="Output:"
String: A series of characters.

Comment: A note in a program that the Python interpreter ignores.

List: A collection of items in a particular order.

Loop: Work through a collection of items, one at a time.

Dictionary: A collection of key-value pairs.

Key: The first item in a key-value pair in a dictionary.

Value: An item associated with a key in a dictionary.

Conditional Test: A comparison between two values.

Float: A numerical value with a decimal component.

Boolean Expression: An expression that evaluates to True or False.
```

## 6-5: Rivers

Make a dictionary containing three major rivers and the country each river runs through. One key-value pair might be `"nile": "egypt"`.

- Use a loop to print a sentence about each river, such as *The Nile runs through Egypt.*
- Use a loop to print the name of each river included in the dictionary.
- Use a loop to print the name of each country included in the dictionary.

```python title="rivers.py"
rivers = {
    "nile": "egypt",
    "mississippi": "united states",
    "fraser": "canada",
    "kuskokwim": "alaska",
    "yangtze": "china",
    }

for river, country in rivers.items():
    print(f"The {river.title()} flows through {country.title()}.")

print("\nThe following rivers are included in this data set:")
for river in rivers.keys():
    print(f"- {river.title()}")

print("\nThe following countries are included in this data set:")
for country in rivers.values():
    print(f"- {country.title()}")
```

```title="Output:"
The Nile flows through Egypt.
The Mississippi flows through United States.
The Fraser flows through Canada.
The Kuskokwim flows through Alaska.
The Yangtze flows through China.

The following rivers are included in this data set:
- Nile
- Mississippi
- Fraser
- Kuskokwim
- Yangtze

The following countries are included in this data set:
- Egypt
- United States
- Canada
- Alaska
- China
```

## 6-6: Polling

Use the code in *favorite_languages.py* (page 112).

- Make a list of people who should take the favorite languages poll. Include some names that are already in the dictionary and some that are not.
- Loop through the list of people who should take the poll. If they’ve already taken the poll, print a message thanking them for responding. If they haven’t, print a message inviting them to do so.

```python title="polling.py"
favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
}

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")

print("\n")

coders = ["phil", "josh", "david", "becca", "sarah", "matt", "danielle"]
for coder in coders:
    if coder in favorite_languages.keys():
        print(f"Thank you for taking the poll, {coder.title()}!")
    else:
        print(f"{coder.title()}, what's your favorite programming language?")
```

```title="Output:"
Jen's favorite language is Python.
Sarah's favorite language is C.
Edward's favorite language is Ruby.
Phil's favorite language is Python.

Thank you for taking the poll, Phil!
Josh, what's your favorite programming language?
David, what's your favorite programming language?
Becca, what's your favorite programming language?
Thank you for taking the poll, Sarah!
Matt, what's your favorite programming language?
Danielle, what's your favorite programming language?
```

## 6-7: People

Start with the program you wrote for Exercise 6-1. Make two new dictionaries representing different people, and store all three dictionaries in a list called `people`. Loop through your list of people. As you loop through the list, print everything you know about each person.

```python title="people.py"
```

```title="Output:"
```

## 6-8: Pets

Make several dictionaries, each representing a different pet. In each dictionary, include the kind of animal and the owner’s name. Store these dictionaries in a list called `pets`. Next, loop through your list and print everything you know about each pet.

```python title="pets.py"
```

```title="Output:"
```

## 6-9: Favorite Places

Make a dictionary called `favorite_places`. Think of three names to use as keys in the dictionary, and store one to three favorite places for each person. To make this exercise a bit more interesting, ask some friends to name a few of their favorite places. Loop through the dictionary and print each person’s name and their favorite places.

```python title="favorite_places.py"
```

```title="Output:"
```

## 6-10: Favorite Numbers

Modify your program from Exercise 6-2 so each person can have more than one favorite number. Then print each person’s name along with their favorite numbers.

```python title="favorite_numbers_2.py"
```

```title="Output:"
```

## 6-11: Cities

Make a dictionary called `cities`. Use the names of three cities as keys in your dictionary. Create a dictionary of information about each city and include the country the city is in, its approximate population, and one fact about the city. The keys for each city’s dictionary should be something like `country`, `population`, and `fact`. Print the name of each city and all the information you have stored about it.

```python title="cities.py"
```

```title="Output:"
```
