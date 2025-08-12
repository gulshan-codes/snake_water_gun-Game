#Q1 
''' We all have played snake, water gun game in our childhood. If you haven't, google the
rules of this game and write a python program capable of playing this game with the
user.  '''

import random
'''
-1 = snake
 0 = water
 1 = gun
'''
computer = random.choice([-1,0,1])
you = input("Enter your choice (s for Snake, w for Water, g for Gun): ").lower()
game_dict = { "s": -1, "w": 0, "g": 1}

if(you not in game_dict):
    print("Invalid choice! Please enter 's', 'w', or 'g'.")
    exit ()

reverse_dict = {-1: "Snake", 0: "Water", 1: "Gun"}

you = game_dict[you]

print(f"You Chose: {reverse_dict[you]}\nComputer chose: {reverse_dict[computer]}")

if(computer == you):
    print("Its a Draw!")

else:
    if(computer == -1 and you == 0):
        print("You Lose!")

    elif(computer == -1 and you == 1):
        print("You Win!")

    elif(computer == 0 and you == -1):
        print("You Win!")    

    elif(computer == 0 and you == 1):
        print("You Lose!")

    elif(computer == 1 and you == -1):
        print("You Lose!")

    elif(computer == 1 and you == 0):
        print("You Win!")     

    else: 
        print("Something is wrong.")





