## FUNCTIONS - IT IS A GROUP OF STATEMENTS PERFORMING A SPECIFC TASK.
# HELPS TO DO REPITATIVE WORK CONCISELY

# def avg():        # FUNCTION DEFINATION
#     a = int(input("Enter your number here :"))
#     b = int(input("Enter your number here :"))
#     c = int(input("Enter your number here :"))

#     average = ( a+b+c)/3
#     print(average)

# avg()  # FUNTION CALL  
# avg()

## FUNTION WITH ARGUMENT


# def greet(name, ending):        # here name is an argument
#     print(" Good day," + name)
#     print(ending)


# greet("snehil", " thank you") 
# greet("sirjan","thank you") 

## Return in function


# def greet(name, ending):        
#     print("Good day," + name)
#     print(ending)
#     return "enjoy your day"   # Return gives its value to variable if present like here a is variable and to execute it print the variable

# a = greet("snehil", " thank you") 
# print(a)
# greet("sirjan","thank you") 

# By defult parameter

# def greet(name, ending="thank you"):        # here thank you is defult parameter it uses when the value is not give
#     print(f" Good day,{name}")
#     print(ending)


# greet("snehil", " thanks") 
# greet("sirjan") 

## RECURSION -RECURSION IS A FUNCTION WHICH CALLS ITSELF. 

'''
factorial(0) = 1
factorial(1) = 1 
factorial(2) = 1 * 2
factorial(3) = 1 * 2 * 3
factorial(4) = 1 * 2 * 3 * 4
factorial(5) = 1 * 2 * 3 * 4 * 5
factorial(n) = 1 * 2 * 3 * 4 * 5 *..... n-1 * n

factorial(n) = n * factorial(n-1)

'''
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

n = int(input("Enter a number here :"))
print(f"The factorial of this numbern is : {factorial(n)}")