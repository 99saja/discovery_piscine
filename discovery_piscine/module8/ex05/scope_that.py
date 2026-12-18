#!/usr/bin/env python3

def add_one(x):
	x += 1
	#print(x)

num = 5
print(num)
add_one(num)
print(num)
#The idea is that when the variable is printed before and after the function, you will notice that its value has not changed and printed the same number twice, because the change became a local version of the function (Local Scope) and did not affect the original variable outside the function (Global Scope).