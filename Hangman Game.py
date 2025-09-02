import random

#List of predefined words
words = ["apple", "mango", "grape", "guava", "olive", "melon", "lemon"]

#Select a random word
word = random.choice(words)
word_letter = list(word)
guessed_letters = ["_"] * len(word)

#Game Settings
attempts = 6
used_letters = []
print("WELCOME, to Hang-Man game")
print("Hint : A name of fruit with five letters,")
print("Guess the word : ", " ".join(guessed_letters))

#Main game loop
while attempts > 0 and "_" in guessed_letters:
    guess = input("\nEnter a letter : ").lower()

    #Validate Input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in used_letters:
        print("You already guessed that letter.")
        continue

    used_letters.append(guess)

    #Check if guess is in the word
    if guess in word_letter:
        for i in range(len(word)):
            if(word[i] == guess):
                guessed_letters[i] = guess
        print("Good Guess!")
    else:
        attempts -= 1
        print(f"Wrong guess! Attempts left : {attempts}")

    print("Word : ", " ".join(guessed_letters))
    print("Used letters : ", ",".join(used_letters))

#Game Result
if "_" not in guessed_letters:
    print("\nCongratulations! You guessed the word :", word)
else:
    print("\nOut of attempts! The word was :", word)