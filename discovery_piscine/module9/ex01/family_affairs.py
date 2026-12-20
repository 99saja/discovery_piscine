#!/usr/bin/env python3
#Python’s built-in filter() function extracts elements from an iterable (like a list or tuple) that satisfy a specific condition. It returns a memory-efficient filter object (an iterator), which you typically convert into a list or tuple to view or reuse the results.
#Syntax
#filter(function, iterable)
#• function. A test function that returns True (keep the item) or False (discard the item).
#• iterable. The sequence or collection you want to filter (e.g., list, tuple, set
def find_the_redheads(dupont_family):
	return list(filter(lambda name : dupont_family[name] == "red",dupont_family.keys()))
	#A lambda function in Python is a small, unnamed (anonymous) function written in a single line. It’s designed for quick, throwaway logic where writing a full def function feels like overkill.
	#lambda arguments: expression
	#• lambda: The keyword that starts the function.
	#• arguments: The inputs (just like parameters inside parentheses in a normal function).
	#• : expression: A single calculation or condition that is automatically returned (you never type the word return).

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))