#!/usr/bin/env python3

user_num = int(input("Enter a number"))
print()  # Prints a blank line
num = 0
while num <= 9 : 
    print(f"{num} x {user_num} = {num * user_num}")
    num = num + 1
