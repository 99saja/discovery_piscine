#!/usr/bin/env python3

users_age = int(input("Please tell me your age: "))
print(f"You are currently {users_age} years old.")

counter = 0
years = 10
while counter < 3 :
    print(f"In {years} years, you'll be {users_age + years} years old.")
    years += 10
    counter += 1