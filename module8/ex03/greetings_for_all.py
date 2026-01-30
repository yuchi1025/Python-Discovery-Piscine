#!/usr/bin/env python3
import sys

def greetings(name="noble stranger"):
	if isinstance(name, str):
		print(f"Hello, {name}.")
	else:
		print("Error! It was not a name.")


if len(sys.argv) == 1:
	greetings('Alexandra')
	greetings('Wil')
	greetings()
	greetings(42)

