#!/usr/bin/env python3
#shebang
import sys
import re
#re.findall() searches a string for all non-overlapping matches of a regular expression pattern and returns them as a list. If no matches are found, it returns an empty list [].
if  len(sys.argv) == 3 :
	words = re.findall(sys.argv[1],sys.argv[2])
	count = len(words)
	if(count == 0) :
		print("none")
	else:
		print(count)
else:
    print("none")

	
#Syntax
#import re
#matches = re.findall(pattern, string, flags=0)
#• pattern. The regular expression to search for (always use raw strings like r"..." so Python doesn't misinterpret backslashes).
#• string. The text you are searching through.
#• flags (optional). Modifiers like re.IGNORECASE (case-insensitive) or re.MULTILINE.