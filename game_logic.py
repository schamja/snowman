# game_logic.py

import random
from ascii_art import STAGES


# ----------------------------
# Begrüßung des Spielers
# ----------------------------
def greet_user():
    """
      Begrüßt den Spieler und erklärt kurz die Spielregeln.
    """
    print("\n Willkommen bei Snowman Meltdown! \n")
    print("Errate das geheime Wort, bevor der Schneemann vollständig schmilzt!\n")


# ----------------------------
# Auswahl eines zufälligen Wortes
# ----------------------------
def get_random_word():
    """
      Wählt zufällig ein Wort aus einer vordefinierten Liste aus.
    """
    words = ["winter", "snowman", "frost", "eis", "schnee", "kalt"]
    return random.choice(words)

# ----------------------------
# Anzeige des aktuellen Spielzustands
# ----------------------------
def display_game_state(mistakes, secret_word, guessed_letters):
    """
     Zeigt die aktuelle ASCII-Art-Phase des Schneemanns und das geheime Wort
     mit bereits erratenen Buchstaben an.

     Parameter:
         mistakes (int): Anzahl der bisherigen falschen Versuche
         secret_word (str): Das zu erratende Wort
         guessed_letters (set): Menge der bereits geratenen Buchstaben
     """
    # ASCII-Art
    print(STAGES[mistakes])

    # Wort mit Unterstrichen und erratenen Buchstaben
    display_word = " ".join([letter if letter in guessed_letters else "_" for letter in secret_word])
    print(f"\nGeheimes Wort: {display_word}\n")

# ----------------------------
# Eingabevalidierung für den Spieler
# ----------------------------

def get_valid_guess(guessed_letters):
    """
    Fordert den Spieler auf, einen Buchstaben einzugeben.
    Stellt sicher, dass nur ein einzelner alphabetischer Buchstabe akzeptiert wird
    und dass er noch nicht geraten wurde.

    Parameter:
        guessed_letters (set): Menge der bereits geratenen Buchstaben
    Rückgabe:
        str: Der gültige Buchstabe
    """
    while True:
        guess = input("Bitte gib einen Buchstaben ein: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Bitte gib nur einen einzelnen Buchstaben ein.\n")
        elif guess in guessed_letters:
            print("Diesen Buchstaben hast du bereits geraten.\n")
        else:
            return guess

# ----------------------------
# Hauptspiel-Logik
# ----------------------------
def play_game():
    """
        Führt ein einzelnes Spiel aus:
        - Begrüßt den Spieler
        - Wählt ein zufälliges Wort
        - Führt die Spielschleife durch
        - Überprüft Gewinn- und Verlustbedingungen
    """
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
    """
    Startet das Spiel und fragt den Spieler nach jedem Durchgang,
    ob er erneut spielen möchte.
    """
    while True:
        play_game()
        replay = input("Möchtest du noch einmal spielen? (j/n): ").lower()
        if replay != "j":
            print("\nDanke fürs Spielen! Auf Wiedersehen!\n")
            break
