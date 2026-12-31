# Q.1 Write a program to print multiplication table of a give number using for loop

n = int(input("Enter a number :"))

for i in range(1,11):
    print(f"{n}*{i} = {n*i}")

#OR
# while loop
i = 1

while(i<11):
    print(f"{n}*{i} = {n*i}")
    i +=1

# Q.2 Write a program  to greet all persons name stored in a list l which starts with S.
l = ["Harry","Sachin", "Sohan", "Rahul"]

l = ["Harry","Sachin", "Sohan", "Rahul"]


for name in l:
    if(name.startswith("S")):
        print(f"hello {name}")


# Q.3  Write a program to find whether a give number is prime or not.

number = int(input("Enter a number :"))

for i in range(2,number):
    if(number%i == 0):
        print("It is not a prime number")
        break

else:
    print("It is a prime number")


# Q.4 Write a program to find the sum of first n natural numbers using while loop.


n = int(input("Enter a number :"))
i = 1
sum = 0

while(i<=n):
    sum += i
    i +=1

print(f"Natural sum of {n} is {sum}")    

# Q.5 Find factorial of given number.

# FACTORIAL - let 5 - 1* 2* 3 *4* 5 = 120

n = int(input("Enter a number :"))

product = 1 

for i in range(1,n+1):
    product *= i
  
print(f" factorial of {n} is :{product}")    

# Q.9 Write a program to print multiplication table of n using for loop in reversed order.


n = int(input("Enter a number :"))

for i in range(1,11):
    print(f"{n}*{11-i} is = {n*(11-i)}")  
  



