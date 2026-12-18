#!/usr/bin/env python3

import sys

if len(sys.argv) == 1 :
	print("none")
else :
	for word in sys.argv[1:]:
		if word.find("ism", len(word) - 3)  == -1:
			print(f"{word}ism")
#Error on missing. Use .index() if you want Python to raise a ValueError instead of returning -1 when the substring is missing.