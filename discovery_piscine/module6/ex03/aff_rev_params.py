#!/usr/bin/env python3
#shebang
import sys
if len(sys.argv) <= 2  :
    print("none")
else :
	for words in reversed(sys.argv[1:]):
		print(words)

#else:
  #  i = len(sys.argv) - 1  
  #  while i >= 1:        
 #       print(sys.argv[i])
   #     i -= 1          