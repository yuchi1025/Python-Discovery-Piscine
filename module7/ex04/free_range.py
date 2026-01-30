#!/usr/bin/env python3
import sys

if len(sys.argv) != 3:
	print("none")
else:
	print("[", end = "")
	for i in list(range(int(sys.argv[1]), int(sys.argv[2]) + 1)):
		if i != int(sys.argv[2]):
			print(i, end = ", ")
		else:
			print(i, end = "")
	print("]")
