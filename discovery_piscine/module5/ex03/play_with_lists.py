#!/usr/bin/env python3

list_num = list([2, 8, 9, 48, 8, 22, -12, 2])
new_lnum = list()
print(f"Original list: {list_num}")
counter = 0
while counter < len(list_num) :
    if list_num[counter] > 5 :
        new_lnum.append(list_num[counter] + 2)
    counter += 1
unique_numbers = set(new_lnum)
print(unique_numbers)
#Important: The subject displays curly braces { }, which means it displays a Set. Python Sets do not guarantee that order.
