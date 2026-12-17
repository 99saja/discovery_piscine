#!/usr/bin/env python3

user_num1 = int(input("Give me the first number: "))
user_num2 = int(input("Give me the second number: "))

print("Thank you!")
print(f"{user_num1} + {user_num2} = {user_num1 + user_num2}")
print(f"{user_num1} - {user_num2} = {user_num1 - user_num2}")
if user_num2 == 0 :
    print("Error: Cannot divide by zero.")
else :
    print(f"{user_num1} / {user_num2} = {user_num1 / user_num2:g}")
print(f"{user_num1} * {user_num2} = {user_num1 * user_num2}")
#:g hides unnecessary decimal yellows.