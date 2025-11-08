# Hangman Game
import random

words = ["python", "java", "programming", "hangman", "developer"]
word = random.choice(words)
guesses = ''
turns = 7

print("Welcome to Hangman!")

while turns > 0:
    failed = 0
    for char in word:
        if char in guesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            failed += 1
    print()

    if failed == 0:
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ")
    guesses += guess

    if guess not in word:
        turns -= 1
        print("Wrong guess. You have", turns, "more turns.")
        if turns == 0:
            print("You Lost! The word was:", word)
