
# Q.6 Wirte a program to print the following star pattern.
#     *
#   * * * 
# * * * * *  for n = 3


n = int(input("Enter a number :"))

i = 1

for i in range(i,n+1):
    print(" "* (n-i),end="")   #(n-i) ? -- n= 3 .1st i =1 so 3-1 =2 so 2dash will print, 2nd i =2 so 3-2 = 1 so 1 dash will print, 3rd i= 3 so 3-3 = 0 so no dash will print.
    print("*"* (2*i-1),end="")   # end="" it prevent pythan to add a new line.
    print("")



# Q.7 Wirte a program to print the following star pattern.
# *
# *** 
# *****  for n = 3


n = int(input("Enter a number :"))

i = 1


for i in range(i,n+1):
    # print(" "* (n-1),end="")   # no dash needed 
    print("*"* (2*i-1),end="")
    print("")


# Q.8 Wirte a program to print the following star pattern.
# ***
# * *
# *** N =3



n = int(input("Enter a number :"))
i = 1

for i in range(i,n+1):
    if(i == 1 or i== n):
        print("*"* n , end="")

    else:
        print("*",end="")
        print(" "* (n-2), end="")
        print("*",end="")
    print("")             # it add a new line after each print


