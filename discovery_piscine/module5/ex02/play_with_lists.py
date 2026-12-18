#!/usr/bin/env python3

list_num = list([2, 8, 9, 48, 8, 22, -12, 2])
new_lnum = list()
print(f"{list_num}")
count = 0
while count < len(list_num) :
    if list_num[count] > 5 :
        new_lnum.append(list_num[count] + 2)
    count += 1
print(f"{new_lnum}")