import random
import pygame

while True:
    print("\n\n\nHEY! WELCOME BACK TO STONE PAPER SCISSOR\n\n")
    n = (input("1 = Stone\n2 = Paper\n3 = Scissors\n\nENTER YOUR CHOICE: "))
    x = random.randint(1,3)
    # print(x,n)
    if n =="1":
        my = "STONE"
    elif n =="2":
        my = "PAPER"
    elif n =="3":
        my = "SCISSOR"
    else:
        # my = None
        print("\n\n\n                      {**HINT - TRY TO READ THE INSTRUCTIONS**} :)")
        continue
    if x ==1:
        bot = "STONE"
    elif x ==2:
        bot = "PAPER"
    elif x ==3:
        bot = "SCISSOR"
    # else:
    #     print("\n\n\n                      {**HINT - TRY TO READ THE INSTRUCTIONS**} :)")
    #     continue
    print(f"\nYOUR CHOICE : {my}")
    m = input("\nDO YOU WANT TO KEEP YOUR CHOICE?\nY --> YES\nN --> NO\nQ --> QUIT\nENTER --> ").capitalize()
    print(f"\nTHE BOT CHOOSE --> {bot}")
    if m == "Y":
        
        if n==str(x):
            print("\nDRAW :):")
        elif (n=="1" and str(x)=="2") or (n=="2" and str(x)=="3") or (n=="3" and str(x)=="1"):
            print('\nYOU LOST :(')
        elif (n=="1" and str(x)=="3") or (n=="2" and str(x)=="1") or (n=="3" and str(x) =="2"):
            print('\nYOU WON!!! :)')
        else:
            print("\nINVALID INPUT!")
        c = (input("\nWant a rematch?\nPress 1 for a rematch\nOr Press anything else to exit\nENTER--> "))
        if c == "1":
            continue
        else:
            print("\nYOU ARE LEAVING? :( LET'S PLAY AGAIN SOON ;D\nSEE YOU")
            break
        # pass
    elif m == "N":
        continue
    elif m == "Q":
        print("\nYOU ARE LEAVING? :( LET'S PLAY AGAIN SOON ;D\nSEE YOU")
        break
    else:
        print("\n\n\n                      {**HINT - TRY TO READ THE INSTRUCTIONS**} :)")
        continue



