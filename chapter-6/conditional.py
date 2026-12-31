# CONDITIONALS - like if , elif , else. used to apply sone condition inside the program.



a = int (input("Enter your age:"))

if(a>=18):
    print("your are above the age of consent")
    print("Good for you")

elif(a<0):
    print("you are entering an invalide age")

elif(a==0):
    print("you are entering 0")

else:
    print("your are below the age of consent")

print("end of program")

#quick quiz: write a program to print yes when the age entered be the user is greater than or equal to 18

a = int(input("Enter your age :"))

if(a>=18):
    print("yes")

else:
    print("No")

# MULTIPLE IF CASE.


a = int (input("Enter your age:"))

# 1st if
if(a%2 == 0):                 # a separate if case. if can be use seperately not elif & else.
    print("a is even number")

# 2nd if with its elif & else
if(a>=18):
    print("your are above the age of consent")
    print("Good for you")

elif(a<0):
    print("you are entering an invalide age")

elif(a==0):
    print("you are entering 0")

else:
    print("your are below the age of consent")
