# Write a simple base version that:

# 1) Chooses a secret word from a list

# 2) Lets the player guess letters

# 3) Tracks correct and incorrect guesses

# 4) Ends when:

#     Player guesses all letters

#     Player runs out of attempts

import random

# Initializing everyhting I want
words = ["one", "two", "three", "four"]
secret_word = random.choice(words)
guessed_letters = []
letters = set(secret_word)
guessed = False
current_word = ["_" for _ in secret_word]
wrong_guesses = 0

# Main loop
while not guessed:
    # The game
    guess = input(f"Guess a letter or the word: ").lower()
    if guess == secret_word:
        guessed = True
        print (f"Congrats!! You guessed the word")
    elif guess in letters:
        guessed_letters.append(guess)
        letters.remove(guess)
        print (f"Correct guess!!")
        for i in range(len(secret_word)):
            if guess == secret_word[i]:
                current_word[i] = guess
        print("Current guessed word:", " ".join(current_word))
    else:
        print (f"Incorrect guess!!")
        guessed_letters.append(guess)
        wrong_guesses += 1
        
    # If the user wins
    if "_" not in current_word:
        guessed = True
        print (f"Congrats!! You guessed the word: {secret_word}")

    # If the user loses
    if wrong_guesses >= 10:
        print (f"Game Over!! You ran out of attempts.")
        print (f"The secret word was: {secret_word} and you guessed these letters: {guessed_letters}")
        break