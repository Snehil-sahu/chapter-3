# SETS - it is a collection of non- repetative elements
  # set & dictionary both uses {}.
# e = set()   # empty set 

# s= {1,5,9,2,44,5, 6,44 ,"snehil"}

# print(s)


# METHODS OF SETS
# s.add(3333)    # add new elements
# print(s,type(s))
# set.clear()    # clear set
# print(set)
# s.remove(1)  # remove the element
# print(s)
# s.pop()      # remove any  random element 


s1 = { 1, 45, 7,86}
s2 = {45 ,87, 10, 62}

print(s1.union(s2))       # GIVE US A NEW UNITED SET
print(s1.intersection(s2))    # IT PROVIDE US SET OF SIMILAR ELEMENTS
print({1,45}.issubset(s1))     # it ensure that the sub is a part of the set or not by boolen.
print(s1.issuperset({3,2}))
