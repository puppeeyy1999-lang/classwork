# import random
#
# secret = []
# while len(secret) < 3:
#     num = random.randint(1, 10)
#     if num not in secret:
#         secret.append(num)
#
#
# player = []
# print("Enter 3 different numbers from 1 to 10:")
# while len(player) < 3:
#     val = int(input(f"Your guess {len(player) + 1}: "))
#     if 1 <= val <= 10 and val not in player:
#         player.append(val)
#     else:
#         print("Error! Number must be between 1 and 10 and cannot repeat.")
#
#
# matches = 0
# for p in player:
#     if p in secret:
#         matches += 1
#
# print("\nLottery Results:")
# print("Drawn numbers:", secret)
# print("Your numbers:", player)
# print(f"Number of matches: {matches}")

secret_word = "python"
guessed_letters = []
tries = 6

print("Welcome to Hangman-lite!")

while tries > 0:
    display = ""
    won = True
    for ch in secret_word:
        if ch in guessed_letters:
            display += ch + " "
        else:
            display += "_ "
            won = False

    print("\nWord:", display)

    if won:
        print("Congratulations! You guessed the entire word!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed this letter before.")
        continue

    guessed_letters.append(guess)

    if guess not in secret_word:
        tries -= 1
        print(f"No such letter! Remaining tries: {tries}")
    else:
        print("Correct, that letter is in the word!")

if tries == 0:
    print(f"\nYou lost! The secret word was: {secret_word}")