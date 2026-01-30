#!/usr/bin/env python3
import sys

def shrink(string):
	print(string[:8])

def enlarge(string):
	n = len(string)
	result = string
	while n < 8:
		result = result + "Z"
		n += 1
	print(result)

if len(sys.argv) == 1:
	print("none")
else:
	for i in sys.argv:
		if i != "./methods_everywhere.py":
			if len(i) > 8:
				shrink(i)
			elif len(i) < 8:
				enlarge(i)
			else:
				print(i)
