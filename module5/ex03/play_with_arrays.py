#!/usr/bin/env python3
ori_arr = [2, 8, 9, 48, 8, 22, -12, 2]
print(ori_arr)
mod_arr = []
for i in set(ori_arr):
	if i >= 5:
		mod_arr.append(i + 2)
print(mod_arr)
