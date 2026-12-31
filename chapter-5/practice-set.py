# Q.1 write a program to create a dictionary of hindi words with vales as their English translation.
# provide user with an option to look it up!

# words = {
#     "madad":"help",
#     "billi":"cat",
#     "achha":"good"
# }                                     
# word = input("Enter the word you want meaning of :")
# (words[word])


# Q.2 Write a program to input eight numbers from the users and display all the unique numbers(once)
 
# s = set()
# n = int(input("Enter your number : "))
# s.add(n)                                   # also write it as s.add(int(s)) if you not take input as int.
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# n = int(input("Enter your number : "))
# s.add(n)
# print(s)

 # Q.3 Can we have a set with 18(int) and '18' (str) as value in it.

# s = set()

# s.add(18)
# s.add("18")

# print(s)   


# Q.4 What will be the lengh of the set s:
# s = set()
# s.add(20)
# s.add(20.0)    # if numerical value of int & floting numer are same so their value returns true
# s.add('20') # lengh of the lenth after this operations?

# print(len(s))

# Q.5 s = {}
# Whate is the type of 's'?

# s = {}
# print(type(s))


# Q.6 Create an empty dictionary. Allow 4 friends to enter their favorite food as value and use key as their names.Assume that the are unique.

# d = {}

# name = input("Enter friends name:")
# food = input(" Enter food name:")
# d.update({name:food})

# name = input("Enter friends name:")
# food = input(" Enter food name:")
# d.update({name:food})

# name = input("Enter friends name:")
# food = input(" Enter food name:")
# d.update({name:food})

# name = input("Enter friends name:")
# food = input(" Enter food name:")
# d.update({name:food})

# print(d)


# Q.7 If the names of 2 friends are the same;what will happen to program in problem 6 ?

# our program follow the most recent update like rohan: biryani,....rohan ; rajma . Rajma will in consideration.

# Q.8 If language of the two friends are same ; what wil happen to the progaram in problem 6?

# here value can be same , No problem.

# Q.9 Canyou change the value inside a list which is contained in set S?
# s = { 8, 4, "snehil" ,[1,2]}

# ANS - list cannot placed inside a set.indexing is Not appliable in set
