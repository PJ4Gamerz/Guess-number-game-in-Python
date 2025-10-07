import random
lower_bound=1
upper_bound=10
max_attempt=5
secret_number=random.randint(lower_bound,upper_bound)

def get_guess():
    while True:
        guess=int(input("Guess the number between 1 to 10"))
        if lower_bound <= guess <= upper_bound:
            return guess
        else:
            print("Invalid input")

def check_guess(guess,secret_number):
    if guess == secret_number :
        return "Correct"
    elif guess<secret_number :
        return "Too Low"
    else :
        return "Too High"


def playgame():
    attempt=0
    Won=False
    while attempt<max_attempt:
        attempt += 1
        guess=get_guess()
        result=check_guess(guess,secret_number)
        if result=="Correct":
            print(f"Congratulations you guessed the secret number {secret_number} in {attempt} attempt again.")
            Won=True
            break
        else:
            print(f" {result} .try again")
    if not Won:
        print(f"sorry ran out of attempts the secret number is{secret_number}")

print("Welcome to number guessing game")
playgame()