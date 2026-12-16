#!/usr/bin/env python3

num1 = 0
while num1 <= 10 :
    num2 = 0 

    print(f"Table of {num1}: " , end=" ")
    while num2 <= 10 :
        print(num1 * num2 , end=" ")
        num2 += 1
    print() #add one new line 
    num1 += 1