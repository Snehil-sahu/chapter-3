## Q.1 Write a program using function to find greatest of four numbers

def n(a,b,c,d):
    
    if(a>b and a>c and a>d):
        return "A is greatest of all"

        
    elif(b>a and b>c and b>d):
        return "B is greatest of all"

    elif(c>a and c>b and c>d):
        return "C is greatest of all"

    else:
        return " D is greatest of all"

a = int(input("Enter a number here :"))
b = int(input("Enter b number here :"))
c = int(input("Enter c number here :"))
d = int(input("Enter d number here :"))


print(n(a,b,c,d))        

# Q.2 Write a python program using function to convert Celsius to Fehrenheit.

def f_to_c(f):
    return 5*(f-32)/9

f  = int(input("Enter temperature in F :"))
c = f_to_c(f)
print(f"{round(c,2)} degree C") 

# Q.3 How do you prevent a pythan print() function to print a new line at end?

print("a")
print("b")
print("c", end="")
print("d", end="")

# Q.4 Write a recursive function to calculate the sum of first n natural numbers.

'''
sum(1) = 1
sum(2) = 1 + 2
sum(3) = 1 + 2 + 3
sum(4) = 1 + 2 + 3 + 4
sum(5) = 1 + 2 + 3 + 4 + 5

sum(n) = 1 + 2 + 3 + 4 + 5....n-1 + n
sum(n) sum(n-1) + n

# '''

def sum(n):
    if(n==1):     # this is limit to stop the function and it must be applied to avoid program crash.
        return 1
    return sum(n-1) + n

print(sum(4))

# Q.5 Write a python function to print first n lines of the following patter:
# ***
# **
# *   for n = 3

def pattern(n):
    if(n==0):
        return   # if the condition is true it stop the function right now.
    print("*"* n)
    pattern(n-1)

pattern(5) 

# Q.6 Write a python function which convert inches to cms.
def inches_to_cms(inch):
    return inch * 2.54


n = int(input("Enter value in inches :"))
print(f" the corresponding value in cms is {inches_to_cms(n)}")

# Q.7 write a python function to remove a given word from a list and strip it at the same time.
def rem(l,word):
    n =[]
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

l =["snehil", "rohan", "shubham","an"]
print(rem(l,"an"))

# Q.8 Write a python function to print multiplication table of a given number.
  
n = int(input("Enter your number:"))


def table():
    for i in range(1,11):
        print(f"{n} * {i} is : {n*i}")
  

table()

