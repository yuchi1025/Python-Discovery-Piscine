#!/usr/bin/env python3
num = 0
while num < 11:
	print("Table of " + str(num) + ":", end = ' ')
	n = 0
	while n < 11:
		if n != 10:
			print(str(num * n), end = ' ')
		else:
			print(str(num * n))
		n += 1
	num += 1 
