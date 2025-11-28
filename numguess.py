import random
import os

# Leaderboard file
LEADERBOARD_FILE = "leaderboard.txt"

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)

guesses = 0
is_running = True

# Gifts based on rank
gifts = {
    1: "Smart Watch",
    2: "Teddy Bear",
    3: "Toy Car"
}

# ---------------------------
# Save Player to Leaderboard
# ---------------------------
def save_to_leaderboard(name, guesses, rank, gift):
    with open(LEADERBOARD_FILE, "a") as file:
        file.write(f"{name},{guesses},{rank},{gift}\n")


# ---------------------------
# Show Leaderboard
# ---------------------------
def show_leaderboard():
    print("\n=====  LEADERBOARD  =====")

    if not os.path.exists(LEADERBOARD_FILE):
        print("No players yet!")
        return

    # Read leaderboard data
    with open(LEADERBOARD_FILE, "r") as file:
        lines = file.readlines()

    if not lines:
        print("No scores yet!")
        return

    scores = []

    for line in lines:
        try:
            name, guesses, rank, gift = line.strip().split(",")
            scores.append((name, int(guesses), int(rank), gift))
        except:
            continue  # skip bad lines

    # Sort by rank first, then guesses
    scores.sort(key=lambda x: (x[2], x[1]))

    # Display leaderboard cleanly
    for i, (name, guesses, rank, gift) in enumerate(scores, start=1):
        print(f"{i}. {name} — Guesses: {guesses}, Rank: {rank}, Gift: {gift}")


# ---------------------------
# Game Starts
# ---------------------------

print(" Python Number Guessing Game")
print(f"Select a number between {lowest_num} and {highest_num}")

player_name = input("Enter your name: ")

while is_running:

    guess = input("\nEnter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print(" Out of range!")
            print(f"Pick a number between {lowest_num} and {highest_num}")

        elif guess < answer:
            print(" Too low!")

        elif guess > answer:
            print(" Too high!")

        else:
            print(f"\n CORRECT! The answer was {answer}")
            print(f" Total guesses: {guesses}")

            # ---------------- Rank System ----------------
            if guesses <= 3:
                rank = 1
            elif guesses <= 6:
                rank = 2
            elif guesses <= 10:
                rank = 3
            else:
                rank = 4

            print(f" Your Rank: {rank}")

            # Gift
            gift = gifts.get(rank, "No Gift")

            if rank in gifts:
                print(f" You won a: {gift}")
            else:
                print(" You are not in Top 3 — no gift")

            # Save result
            save_to_leaderboard(player_name, guesses, rank, gift)

            # Show leaderboard
            show_leaderboard()

            is_running = False

    else:
        print(" Invalid input! Enter numbers only.")