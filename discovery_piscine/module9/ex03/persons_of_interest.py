#!/usr/bin/env python3

def famous_births(women_scientists):
	sorted_women = sorted(women_scientists.values(),key=lambda women : women["date_of_birth"])
	for women in sorted_women:
		print(f'{women["name"]} is a great scientist born in {women["date_of_birth"]}.')

#sorted_figures = sorted(figures.values(), key=lambda person: person["date_of_birth"], reverse=True)
#if i want to print Ascending
#sorted() function returns a new sorted list from any iterable without modifying the original data
#sorted(iterable, key=None, reverse=False)
#• iterable (Required). Any sequence or collection to sort, such as a list, tuple, string, set, or dictionary.
#• key (Optional). A function that extracts a comparison value from each element before sorting (defaults to None).
#• reverse (Optional). A boolean where True sorts in descending order and False sorts in ascending order (defaults to False)
women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)

#Difference between keys() and values
#Code						What's coming back?
#Women_scientists.keys().   Ada, cecilia
#Women_scientists.values(). Scientists' data
#Women_scientists.items().  Keys and Values together




