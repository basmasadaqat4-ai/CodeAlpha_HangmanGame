import random

# List of words
words = ["apple", "tiger", "house", "plant", "chair"]

# Randomly choose a word
secret_word = random.choice(words)
# Empty list for guessed letters
guessed_letters = []

# Number of wrong attempts
attempts = 6

print("🎮 Welcome to Hangman Game!")

while attempts > 0:

    # Display the word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player won
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word.")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Check input
    if guess in secret_word:
        print("✅ Correct Guess!")
        guessed_letters.append(guess)
    else:
        print("❌ Wrong Guess!")
        attempts -= 1
        print("Remaining attempts:", attempts)

# If attempts finish
if attempts == 0:
    print("\n💀 Game Over!")
    print("The word was:", secret_word)