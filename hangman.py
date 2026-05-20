import random


words = ["apple", "mango", "grapes", "banana", "orange"]


word = random.choice(words)

guessed_letters = []
tries = 6

print(" Welcome to Hangman Game!")

while tries > 0:
    display_word = ""

    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    
    if "_" not in display_word:
        print(" Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    
    if guess in guessed_letters:
        print(" You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    
    if guess not in word:
        tries -= 1
        print(" Wrong guess!")
        print("Remaining tries:", tries)


if tries == 0:
    print("\n Game Over!")
    print("The word was:", word)
    