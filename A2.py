import random
print("===== NUMBER GUESSING GAME =====")
while True:
    number = random.randint(1, 100)
    attempts = 0
    print("\nI have selected a number between 1 and 100.")
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1
        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed correctly.")
            print("Number of attempts:", attempts)
            break
    replay = input("Do you want to play again? (yes/no): ")
    if replay.lower() != "yes":
        print("Thank you for playing!")
        break