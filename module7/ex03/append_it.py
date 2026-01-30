#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
	print("none")
else:
	n = 1
	while n < len(sys.argv):
		if sys.argv[n].find("ism") == -1:
			print(sys.argv[n], end = "")
			print("ism")
		n += 1
