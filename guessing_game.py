import random

def main():
    print("Welcome to the Guessing Game!")
    secret_number = random.randint(1, 100)
    attempts = 5

    while attempts > 0:
       
        guess_input = input("Enter a number between 1 and 100: ")
        try:
            guess = int(guess_input)
        except ValueError:
            print("Please enter a valid number.\n")
            continue  

        
        if guess < secret_number:
            print("Too low.\n")
        elif guess > secret_number:
            print("Too high.\n")
        else:
            print("Correct! You got it \n")
            return  

        attempts -= 1
        print(f"You have {attempts} attempts left.\n")

    print(f"Game over. The number was {secret_number}.\n")


if __name__ == "__main__":
    main()







#import
#functions
#input from user
#variables
#int()
#random.randint()
#conditions
#loop
#return
#__name__ == "__main__"



# Steps to build a guessing game:

# 1. Import the random module to pick a random number
# 2. Define a main function to hold the game logic
# 3. Inside the main function:
#     - Show a welcome message
#     - Use random.randint() to generate a secret number between 1 and 100
#     - Set the number of chances to 5
#     - Start a loop that runs while chances > 0:
#      
# 4. Use if __name__ == "__main__" to run the main function
