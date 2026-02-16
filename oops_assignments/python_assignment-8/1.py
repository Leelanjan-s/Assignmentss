# Write a txt file which has a word in each line like:

# Hands

# Legs

# India

# Crow

# Rain

# ...

# Write a python code to read the file and store the words in the list

# Write a function to guess a word randomly from the list.

# Now, write a function which asks user to guess the chosen word letter by letter.

# Show "incorrect" message to the wrong guessed letter.

# Display letters in the clue word that were guessed correctly.

# Let say word is EVAPORATE

# >>> Welcome to Hangman!

# _ _ _ _ _ _ _ _ _

# >>> Guess your letter: S

# Incorrect!

# You left with 5 chances to guess.

# >>> Guess your letter: E

# E _ _ _ _ _ _ _ E

# ...

# And so on.

# 1)Only let the user guess 6 times, and tell the user how many guesses they have left.

# Keep track of the letters the user guessed.

# 2) If the user guesses a letter they already guessed, don’t penalize them - let them guess again.

# 3)When the player wins or loses, let them start a new game.
import random
def load_words():
    with open("words.txt", "r") as file:
        words = file.read().splitlines()
    return words
def choose_word(words):
    return random.choice(words).upper()
def play_game():
    words = load_words()
    secret_word = choose_word(words)
    guessed_letters = []
    chances = 6
    print("Welcome to Hangman!")
    while chances > 0:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)
        if "_" not in display_word:
            print("You won!")
            break
        guess = input("Guess your letter: ").upper()
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue
        guessed_letters.append(guess)
        if guess not in secret_word:
            chances -= 1
            print("Incorrect!")
            print("You left with", chances, "chances.")
    if chances == 0:
        print("You lost! The word was:", secret_word)
while True:
    play_game()
    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        break

