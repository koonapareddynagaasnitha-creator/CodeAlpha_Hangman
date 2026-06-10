import random
words = ["apple", "tiger", "python", "house", "river"]
word = random.choice(words)
guessed_letters = []
attempts = 6
print("Welcome to Hangman Game!")
while attempts > 0:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print("Wrong guess!")
    else:
        print("Correct guess!")

    if "_" not in display_word:
        print("\n🎉 You won! Word was:", word)
        break

if attempts == 0:
    print("\n💀 You lost! Word was:", word)