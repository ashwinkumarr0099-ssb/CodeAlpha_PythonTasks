import random

def hangman():
    words = ["python", "internship", "developer", "algorithm", "project"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print(" Welcome to Hangman Game!")

    while attempts > 0:
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)

        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word:", word)
            break

        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print(" Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print(f" Wrong guess! Attempts left: {attempts}")

    if attempts == 0:
        print(" Game Over! The word was:", word)

hangman()