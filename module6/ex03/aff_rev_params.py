#!/usr/bin/env python3
import sys

if len(sys.argv) < 3:
	print("none")
else:
	n = len(sys.argv) - 1
	while n > 0:
		print(sys.argv[n])
		n -= 1
