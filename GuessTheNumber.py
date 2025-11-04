import random

random_Num = random.randint(1, 100)

while True:
    userChoice = input("Guess the number or quit(Q) : ")
    if(userChoice == "Q"):
        break

    userChoice = int(userChoice)
    if(userChoice == random_Num):
        print("\nCongratulations, You guess the correct number!!")
        break
    elif(userChoice < random_Num):
        print("your number was too small. Take a bigger guess..")
    else:
        print("your number was too big. Take a smaller guess..")


print("---------GAME OVER----------")

