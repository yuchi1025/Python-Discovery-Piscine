#!/usr/bin/env python3
		
def is_red(pair):
	key, value = pair
	if value == "red":
		return True
	else:
		return False

def find_the_redheads(dic):
	filtered_dic = dict(filter(is_red, dic.items()))
	return list(filtered_dic.keys())

dupont_family = {
	"florian": "red",
	"marie": "blond",
	"virginie": "brunette",
	"david": "red",
	"franck": "red"
}

print(find_the_redheads(dupont_family))

