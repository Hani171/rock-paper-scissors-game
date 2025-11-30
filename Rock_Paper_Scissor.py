""" Rock-Paper-Scissors Game """
import random
import time

# ---------- Function for animation ----------
def animate(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.03)
    print()

# ---------- Game setup ----------
choices = ["rock", "paper", "scissors"]
emojis = {"rock": "🧱", "paper": "📄", "scissors": "✂"}

player_score = 0
computer_score = 0

player_name = input("Enter your name: ")
animate(f"🎉 Welcome to Rock-Paper-Scissors Game, {player_name}! 🎉")
animate("Type rock, paper, scissors to make your choice. Type 'quit' to end the game.")

# ---------- Get number of rounds ----------
while True:
    try:
        rounds = int(input("How many rounds would you like to play? "))
        if rounds <= 0:
            animate("❌ Please enter a number greater than 0!")
            continue
        break
    except ValueError:
        animate("❌ Invalid input! Enter a number.")

# ---------- Main game loop ----------
for r in range(1, rounds + 1):
    while True:
        player_choice = input(f"\nRound {r}: Your turn: ").lower()

        if player_choice == 'quit':
            animate("👋 Thanks for playing!")
            exit()

        if player_choice not in choices:
            animate("❌ Invalid choice! Choose: rock, paper, scissors")
            continue
        break  # Valid input, exit inner input loop

    computer_choice = random.choice(choices)

    # ---------- Animations ----------
    animate("\nRock...")
    time.sleep(0.3)
    animate("Paper...")
    time.sleep(0.3)
    animate("Scissors...\n")

    animate(f"🧑 You: {player_choice} {emojis[player_choice]}")
    animate(f"🤖 Computer: {computer_choice} {emojis[computer_choice]}")

    # ---------- Determine winner ----------
    if player_choice == computer_choice:
        animate("😐 It's a tie!")
    elif (player_choice == 'paper' and computer_choice == 'rock') or \
         (player_choice == 'scissors' and computer_choice == 'paper') or \
         (player_choice == 'rock' and computer_choice == 'scissors'):
        animate(f"🎉 {player_name} Wins this round!")
        player_score += 1
    else:
        animate("⚡ Computer Wins this round!")
        computer_score += 1

    # ---------- Show current scoreboard ----------
    animate("\n--- Scoreboard ---")
    animate(f"{player_name}: {player_score}")
    animate(f"Computer: {computer_score}")

# ---------- After all rounds ----------
animate("\n🎯 All rounds completed! 🎯")
animate("📊 Final Scoreboard:")
animate(f"{player_name}: {player_score}")
animate(f"Computer: {computer_score}")

if player_score > computer_score:
    animate("🏆 Congratulations! You Won the Game!")
elif computer_score > player_score:
    animate("😞 Computer Won the Game! Better luck next time!")
else:
    animate("🤝 It's a Draw!")



            





          
