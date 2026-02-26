#24331A05D4
#list comprehension and dictionary comprehension.
numbers=[1,2,3,4]
list_comp=[n*2 for n in numbers]
dict_comp={n:n*2 for n in numbers}
print("List Comprehension Output:")
print(list_comp)
print("\nDictionary Comprehension Output:")
print(dict_comp)