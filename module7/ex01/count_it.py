#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
	print("none")
else:
	print("parameters:", str(len(sys.argv) - 1))
	for para in sys.argv:
		if para != "./count_it.py":
			print(para, end = "")
			print(":", str(len(para)))

