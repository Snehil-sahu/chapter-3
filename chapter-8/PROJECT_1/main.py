# PROJECT 1 - SNAKE , WATER ,GUN GAME 

import random   # it is a module that generate random numbers
'''
1 for snake 
-1 for water 
0 for gun
'''
computer = random.choice([ -1, 0, 1])
yourstr = input(" Enter your choice :")
youDict = {"s" : 1,"w" : -1,"g": 0}
reverseDict = {1:"Snake", -1 :"Water", 0:"Gun"}

you = youDict[yourstr]

# here we have two variables (computer and you ).
print(f"Computer chose {reverseDict[computer]}\n  you chose {reverseDict[you]}")

if (computer == you):
    print("its a Draw")

else:
    if (computer == 1 and you == -1):
        print("Computer wins")
    elif (computer == -1 and you == 0):
        print("Computer wins")
    elif (computer == 0 and you == 1):
        print("Computer wins")
    elif (computer == -1 and you == 1):
        print("You win")
    elif (computer == 0 and you == -1):
        print("You win")
    elif (computer == 1 and you == 0):
        print("You win")
    else:
        print("something went wrong")






