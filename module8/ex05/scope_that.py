#!/usr/bin/env python3
import sys

def add_one(parameter):
	parameter += 1

if len(sys.argv) == 1:
	var = 42
	print(str(var))
	add_one(var)
	print(str(var))

