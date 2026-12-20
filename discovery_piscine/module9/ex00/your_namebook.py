#!/usr/bin/env python3
#The word Script in Python simply means: a file with Python code that is executed to run a program or do a specific task
def array_of_names(persons):
	names = []
	for first_name , last_name in persons.items():
		full_name = first_name.capitalize() + " " + last_name.capitalize()
		names.append(full_name)
	return names
#In Python, dict.items() returns a dynamic view object containing a dictionary's key-value pairs as (key, value) tuples. It takes no arguments and is primarily used to iterate through both keys and values at the same time
#Append() adds an item to a list
persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))
#In Python, Dictionary is a method of storing data in the form of:
#Key
#Value
#It means that instead of storing data in Arrays or Lists normally, we use Dictionary when each value has a special key in it.
#To reach a certain value:
#print(person["name"])

