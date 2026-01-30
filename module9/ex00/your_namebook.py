#!/usr/bin/env python3

def array_of_names(dic):
	arr = []
	for key, value in dic.items():
		name = key.capitalize() + " " + value.capitalize()
		arr.append(name)
	return arr

persons = {
	"jean": "valjean",
	"grace": "hopper",
	"xavier": "niel",
	"fifi": "brindacier"
}

print(array_of_names(persons))

