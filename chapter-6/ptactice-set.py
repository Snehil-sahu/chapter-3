# Q.1 Write a program to find greatest of four number entered by the users.

a1 = int(input("Enter your number 1 :"))
a2 = int(input("Enter your number 2 :"))
a3 = int(input("Enter your number 3 :"))
a4 = int(input("Enter your number 4 :"))

if(a1>a2 and a1>a3 and a1>a4):
    print("The greatest number is a1")

elif(a2>a1 and a2>a3 and a2>a4):
    print("The greatest number is a2")

elif(a3>a2 and a3>a1 and a3>a4):
    print("The greatest number is a3")

else:
    print("The greatest number is a4")



# # Q.2 Write a program to find  whether a student is passed and failed elif it requires total 40% and at least 23% in each subject to pass. Assume three subjects and take marks as input from the users.

marks1 = int(input("enter your marks 1:"))
marks2 = int(input("enter your marks 2:"))
marks3 = int(input("enter your marks 3:"))

# Findig total percentage
total_percentage = ((marks1 + marks2 + marks3)*100)/300
print(total_percentage)

if(total_percentage>=40 and marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    print("congrats! your are passed")

else:
    print("your are fail, try again next year")    


# ## Q.3 A spam comment is defined as a text containing following keywandd.
# # "make a lot of money", "buy now", "subscribe this", "click this".Write a program to detect these spams.

c1  = "make lot of money"
c2 = "buy now"
c3 = "subscribe this"
c4 = "click this"


message =input("Enter your comment :")

if(c1 in message and c2 in message and c3 in message and c4 in message):
    print("this comment is a spam")


else:
    print("this is not a spam comment")


# # Q.4 Write a program to find whether a given username contain less than 10 characters and not.

username = input("Enter your name :")


if( len(username)<10):
    print("your name has less than 10 characters")

else:
    print("your name has mande than 10 characters")    


# Q.5 Write a program which find out whether a give name is present in list and not .

l = ["Snehil","Manish","Sirjan","Somesh"]

name = input("Enter your name here :")

if(name in l):
    print("your name is in the list")

else:
    print("your name is not in the list")    



# Q.6 Write a program to calculate the grade of a student from his marks from the following scheme :
# 90 -100 => EX
#  80 - 90 => A 
#  70 - 80 => B
#  60 - 70 => C 
#  50 - 60 => D 
#   <50    => F 

mark = int(input("Enter your marks here :"))

if(mark<100 and mark>=90):
    print("your grade is Ex")

elif(mark<90 and mark>=80):
    print("your grade is A")

elif(mark<80 and mark>=70):
    print("your grade is B")

elif(mark<70 and mark>=60):
    print("your grade is C")

elif(mark<60 and mark>=50):
    print("your grade is D")

elif(mark<50):
    print("your grade is F")

    
#Q.7 Write a program to find out whether a give post is taking about "snehil" or not.

post = input("Enter the post :") 

if("snehil" in post.lower()):
    print("This post is taking about Snehil")

else:
    print(" this post is not talking about snehil ")    