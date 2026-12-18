#!/usr/bin/env python3

list_num = list([2, 8, 9, 48, 8, 22, -12, 2])
new_lnum = list()
print(f"Original list: {list_num}")
count = 0
while count < len(list_num) :
    new_lnum.append(list_num[count] + 2)
    count += 1
print(f"New list: {new_lnum}")