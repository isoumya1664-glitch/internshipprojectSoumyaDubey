import random

words = ["python", "apple", "computer", "coding", "hangman"]

secret_word = random.choice(words)

guessed_letters = []

max_attempts = 6
wrong_attempts = 0

print("🎮 Welcome to Hangman Game!")

while wrong_attempts < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        wrong_attempts += 1
        print("❌ Wrong guess!")
        print("Remaining attempts:", max_attempts - wrong_attempts)

# If player loses
if wrong_attempts == max_attempts:
    print("\n💀 Game Over!")
    print("The word was:", secret_word)