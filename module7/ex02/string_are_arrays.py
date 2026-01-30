#!/usr/bin/env python3
import sys
import re

if len(sys.argv) != 2:
	print("none")
else:
	string = sys.argv[1]	
	result = re.findall("z", string)
	if len(result) == 0:
		print("none")
	else:
		n = 0
		while n < len(result):
			if n != len(result) - 1:
				print("z", end = "")
			else:
				print("z")
			n += 1
