#!/usr/bin/env python3

import sys
#We can use it to get information about running the program.
#sys.argv
#The first element: the name of the program.
#The following elements: The values entered by the user.

counter = len(sys.argv) - 1

print (f"Number of parameters: {len(sys.argv) - 1}", end=".\n")