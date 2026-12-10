---
hide:
  - footer
title: "Solutions: Chapter 2"
---

# Solutions - Chapter 2

---

## 2-1: Simple Message

Assign a message to a variable, and then print that message.

```python title="simple_message.py"
msg = "I love learning to use Python."
print(msg)
```

``` title="Output:"
I love learning to use Python.
```

## 2-2: Simple Messages

Assign a message to a variable, and print that message. Then change the value of the variable to a new message, and print the new message.

```python title="simple_messages.py"
msg = "I love learning to use Python."
print(msg)

msg = "It's really satisfying!"
print(msg)
```

``` title="Output:"
I love learning to use Python.
It's really satisfying!
```

## 2-3: Animal Message

Look up the scientific name of an animal you like. Use a variable to represent the animal’s name, and make up a sentence about it. Print your sentence to the screen.

```python title="animal_message.py"
name = "junco hyemalis"
formatted_name = name.capitalize()

msg = f"One of my favorite birds is the {formatted_name}."
print(msg)
```

## 2-4: Animal Cases

Use a variable to represent an animal’s scientific name. Then print that name in lowercase, uppercase, and sentence case.

```python title="animal_cases.py"
name = "junco hyemalis"
formatted_name = name.capitalize()

print(formatted_name.lower())
print(formatted_name.upper())
print(formatted_name.capitalize())
```
