import random

# List of predefined words
words = ["python", "computer", "coding", "hangman", "program", "developer", "algorithm", "function", "variable", "loop"]

# Select a random word
word = random.choice(words)

# Create a list of underscores
guessed_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
attempts = 6

print("======= WELCOME TO HANGMAN GAME =======")


while attempts > 0 and "_" in guessed_word:
    print("\nWord: ", " ".join(guessed_word))
    print("Incorrect Attempts Left:", attempts)
    print("Guessed Letters:", " ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter exists in the word
    if guess in word:
        print("Correct Guess!")

        # Reveal all occurrences of the guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong Guess!")
        attempts -= 1

# Game Result
print("\n=====================")

if "_" not in guessed_word:
    print("Congratulations! You Won!")
    print("The word was:", word)
else:
    print("Game Over!")
    print("You Lost!")
    print("The correct word was:", word)

print("====================")

