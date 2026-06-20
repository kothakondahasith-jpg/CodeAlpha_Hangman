import random
WORDS = ["friends", "time", "internship", "play", "challenge"]
MAX_ATTEMPTS = 6

def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0

    print("Welcome to Hangman!")
    print(f"You have {MAX_ATTEMPTS} incorrect guesses allowed.\n")

    while wrong_guesses < MAX_ATTEMPTS:
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        print("Word: " + display)
        print(f"Wrong guesses left: {MAX_ATTEMPTS - wrong_guesses}")

        if "_" not in display:
            print("\nCongratulations! You guessed the word: " + word)
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")

        elif guess in guessed_letters:
            print("You already guessed that letter.\n")
        else:
            guessed_letters.append(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

    if wrong_guesses == MAX_ATTEMPTS:
        print("You ran out of guesses! The word was: " + word)

if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break