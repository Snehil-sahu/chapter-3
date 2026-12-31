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