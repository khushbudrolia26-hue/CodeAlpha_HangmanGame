
import random

# List of 5 predefined words
words = ["apple", "python", "tiger", "chair", "school"]

# Select a random word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")

# Game loop
while wrong_guesses < max_attempts:

    # Display guessed word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses left:", max_attempts - wrong_guesses)

    # Check if player wins
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        break

    # Take input from player
    guess = input("Guess a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Game over
if wrong_guesses == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", word)
