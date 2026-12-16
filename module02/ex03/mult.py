#!/usr/bin/env python3
enterednum1 =  int(input("Enter the first number: \n"))
enterednum2 =  int(input("Enter the second number: \n"))

result = enterednum1 * enterednum2
print (f"{enterednum1} x {enterednum2} = {enterednum1 * enterednum2}")
if(result > 0) :
    print("The result is positive.")
elif(result < 0) :
    print("The result is negative.")
else:
    print("The result is positive and negative.")