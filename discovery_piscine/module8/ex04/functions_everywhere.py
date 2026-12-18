#!/usr/bin/env python3

import sys
def shrink(txt):
	print(txt[:8])
#slicing txt[start : end]

def enlarge(txt):
	while len(txt) < 8:
		txt += 'Z'
	print(txt)

if len(sys.argv) == 1 :
	print("none")
for word in sys.argv[1:]:
	if len(word) > 8:
		shrink(word)
	elif len(word) < 8:
		enlarge(word)
	else:
		print(word)
	