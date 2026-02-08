import random
print("What do you choose? Type 0 for Rock , 1 for Paper or 2 for Scissors.")
user_choice = int(input("Your Choice: "))
if user_choice > 2:
    print("Invalid Choice, Try Again.")
    exit()
if user_choice == 0:
    print("You chose 'Rock'.")
elif user_choice == 1:
    print("You chose 'Paper'.")
else:
    print("You chose 'Scissors'.")
    
computer_choice = random.randint(0 , 2)

if computer_choice == 0:
    print("Computer chose 'Rock'.")
elif computer_choice == 1:
    print("Computer chose 'Paper'.")
else:
    print("Computer chose 'Scissors'.")
    
if user_choice == 0 and computer_choice == 1:
    print("You Lose!")
elif user_choice == 1 and computer_choice == 0:
    print("You Win!")
elif user_choice == 1 and computer_choice == 2:
    print("You Lose!")
elif user_choice == 2 and computer_choice == 1:
    print("You Win!")
elif user_choice == 1 and computer_choice == 2:
    print("You Win!")
elif user_choice == 2 and computer_choice == 1:
    print("You Lose!")
elif user_choice == 0 and computer_choice == 0:
    print("Woooooooh, it's a Draw")
elif user_choice == 1 and computer_choice == 1:
    print("Woooooooh, it's a Draw")
elif user_choice == 2 and computer_choice == 2:
    print("Woooooooh, it's a Draw")



 