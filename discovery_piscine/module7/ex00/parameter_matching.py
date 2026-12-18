#!/usr/bin/env python3
import sys

if len(sys.argv) != 2 :
	print("none")
else :
	user_word1 = sys.argv[1]
	user_word2 =  input("What was the parameter? ")
	if user_word1 != user_word2 :
		print("Nope, sorry...")
	else :
		print ("Good job!")