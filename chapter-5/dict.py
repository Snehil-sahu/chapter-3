# DICTIONARY - we use it to save date in key & value form. it is unordered,mutable,indexed & cannot contain duplicate keys.

d = {}  # Empty dictionary

marks = {
    "snehil":100,
    "manish":90,
    "sirjan":91,
}
print(marks,type(marks))
print(marks["snehil"])


# DICTIONARY METHODS

print(marks.items())    # return a list of key & value tuples
print(marks.keys())     # return a list of keys
print(marks.values())     # return a list of values
marks.update({"snehil": 99,"riya":100})    # update exiting one and also add new one in doct
print(marks)
print(marks.get("manish"))   #return the value of particular name or key

   # IMP
print(marks.get("manish2")) #prints None
print(marks["manish2"])   # returns an error

print(dict.clear())   # clear dict
print(dict.pop())   # remove the specific key & returns the corresponding value.
print(dict.popitem())  # remove and return a key & value pair
