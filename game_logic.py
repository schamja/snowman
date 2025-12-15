# game_logic.py

import random
from ascii_art import STAGES

def greet_user():
    print("\n Willkommen bei Snowman Meltdown! \n")
    print("Errate das geheime Wort, bevor der Schneemann vollständig schmilzt!\n")


def get_random_word():
    words = ["winter", "snowman", "frost", "eis", "schnee", "kalt"]
    return random.choice(words)


def display_game_state(mistakes, secret_word, guessed_letters):
    # ASCII-Art
    print(STAGES[mistakes])

    # Wort mit Unterstrichen und erratenen Buchstaben
    display_word = " ".join([letter if letter in guessed_letters else "_" for letter in secret_word])
    print(f"\nGeheimes Wort: {display_word}\n")


def get_valid_guess(guessed_letters):
    while True:
        guess = input("Bitte gib einen Buchstaben ein: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Bitte gib nur einen einzelnen Buchstaben ein.\n")
        elif guess in guessed_letters:
            print("Diesen Buchstaben hast du bereits geraten.\n")
        else:
            return guess


def play_game():
    greet_user()
    secret_word = get_random_word()
    guessed_letters = set()
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print(f"(DEBUG) Geheimes Wort: {secret_word}\n")  # Optional zum Testen

    while mistakes < max_mistakes and set(secret_word) != guessed_letters:
        display_game_state(mistakes, secret_word, guessed_letters)
        guess = get_valid_guess(guessed_letters)

        if guess in secret_word:
            guessed_letters.add(guess)
            print(f"Gut gemacht! '{guess}' ist im Wort.\n")
        else:
            mistakes += 1
            print(f"Leider falsch! '{guess}' ist nicht im Wort.\n")

    display_game_state(mistakes, secret_word, guessed_letters)

    if set(secret_word) == guessed_letters:
        print("Herzlichen Glückwunsch! Du hast den Schneemann gerettet!\n")
    else:
        print(f"Der Schneemann ist geschmolzen! Das Wort war '{secret_word}'.\n")


def main():
    while True:
        play_game()
        replay = input("Möchtest du noch einmal spielen? (j/n): ").lower()
        if replay != "j":
            print("\nDanke fürs Spielen! Auf Wiedersehen!\n")
            break
