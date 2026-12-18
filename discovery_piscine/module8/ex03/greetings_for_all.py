#!/usr/bin/env python3

def greetings(name = "noble stranger"): #Default parameter
	if isinstance(name, str):
		print(f"Hello, {name}.")
	else:
		print("Error! It was not a name.")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)

#isinstance() is a built-in Python function that checks whether an object belongs to a specified class or data type, returning True or False.
#syntax
#isinstance(object, classinfo)
#• object. The variable or value you want to check.
#• classinfo. A single type/class, a tuple of multiple types/classes, or a union type 