# Task 4: Closure Practice

def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        guesses.append(letter)

        displayed_word = ""

        for char in secret_word:
            if char in guesses:
                displayed_word += char
            else:
                displayed_word += "_"

        print(displayed_word)

        if "_" not in displayed_word:
            return True

        return False

    return hangman_closure

secret_word = input("Enter the secret word: ")

game = make_hangman(secret_word)

word_guessed = False

while word_guessed == False:
    letter = input("Guess a letter: ")
    word_guessed = game(letter)