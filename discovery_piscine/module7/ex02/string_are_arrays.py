#!/usr/bin/env python3

import sys
import re
if len(sys.argv) == 1 :
	print("none")
else :
	word = re.findall(r"z", sys.argv[1])
	if not word :
		print("none")
	else :
		print("".join(word))
#word ->It is a list returned from re.findall, for example: ['z', 'z', 'z'].
#"" (Two empty separators): is the separator that will be placed between each element and another. Because they are empty, the letters will be pasted right next to each other without spaces or symbols.
#	join ->  The function responsible for the merger.