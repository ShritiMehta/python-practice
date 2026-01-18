import random

while True:
    secret_no = random.randint(1, 10)
    attempts = 3

    while attempts > 0:
        user_input = int(input("ENTER THE NO.: "))
        
        if user_input == secret_no:
            print("YOU GUESSED THE RIGHT NUMBER WOAHHHH!!! ")
            break
        else:
            attempts -= 1
            print("OOPS!! TRY AGAIN.", attempts, "attempts left.")

    else:
        print("THE SECRET NO. WAS", secret_no, "BETTER LUCK NEXT TIME!!")

    play_again = input("Play again? (yes/no): ")
    if play_again != "yes":
        break