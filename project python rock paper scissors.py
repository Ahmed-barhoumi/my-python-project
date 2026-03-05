import tkinter as tk
from random import randint
window = tk.Tk()
window.title("Rock Paper Scissors")
window.configure(bg="black")

total_rounds = 0
current_round = 0
score = 0
cpu_score = 0

choices = ["rock", "paper", "scissors"]

# All labels and buttons (created once, shown/hidden as needed)

# --- Setup screen widgets ---
title_label = tk.Label(window, text="Rock Paper Scissors",
                       bg="black", fg="white", font=("Arial", 30, "bold"))

ask_label = tk.Label(window, text="How many rounds do you want to play?",
                     bg="black", fg="white", font=("Arial", 16))

rounds_entry = tk.Entry(window, font=("Arial", 20), width=5,
                        justify="center", bg="gray20", fg="white",
                        insertbackground="white")

start_button = tk.Button(window, text="Start Game",
                         bg="white", fg="black", font=("Arial", 16, "bold"))

error_label = tk.Label(window, text="", bg="black", fg="red",
                       font=("Arial", 13))

# --- Play screen widgets ---
round_label = tk.Label(window, text="", bg="black", fg="cyan",
                       font=("Arial", 18, "bold"))

score_label = tk.Label(window, text="", bg="black", fg="white",
                       font=("Arial", 16))

choose_label = tk.Label(window, text="Make your choice:",
                        bg="black", fg="white", font=("Arial", 14))

rock_button = tk.Button(window, text="🪨 Rock",
                        bg="gray20", fg="white", font=("Arial", 22))

paper_button = tk.Button(window, text="📄 Paper",
                         bg="gray20", fg="white", font=("Arial", 22))

scissors_button = tk.Button(window, text="✂️ Scissors",
                            bg="gray20", fg="white", font=("Arial", 22))

# --- Result screen widgets ---
you_chose_label = tk.Label(window, text="", bg="black", fg="white",
                           font=("Arial", 18))

cpu_chose_label = tk.Label(window, text="", bg="black", fg="white",
                           font=("Arial", 18))

result_label = tk.Label(window, text="", bg="black", font=("Arial", 22, "bold"))

continue_button = tk.Button(window, text="▶ Continue",
                            bg="cyan", fg="black", font=("Arial", 16, "bold"))

# --- Final screen widgets ---
final_title = tk.Label(window, text="Game Over!", bg="black", fg="cyan",
                       font=("Arial", 28, "bold"))

final_score_label = tk.Label(window, text="", bg="black", fg="white",
                             font=("Arial", 20))

final_result_label = tk.Label(window, text="", bg="black",
                              font=("Arial", 22, "bold"))

play_again_button = tk.Button(window, text="🔄 Play Again",
                              bg="white", fg="black", font=("Arial", 16, "bold"))

quit_button = tk.Button(window, text="✖ Quit",
                        bg="gray20", fg="red", font=("Arial", 16, "bold"),
                        command=window.destroy)
all_widgets = [
    title_label, ask_label, rounds_entry, start_button, error_label,
    round_label, score_label, choose_label,
    rock_button, paper_button, scissors_button,
    you_chose_label, cpu_chose_label, result_label, continue_button,
    final_title, final_score_label, final_result_label,
    play_again_button, quit_button
]


def hide_all():
    for widget in all_widgets:
        widget.grid_remove()


# Screen 1: Setup
def show_setup_screen():
    hide_all()
    error_label.config(text="")
    rounds_entry.delete(0, tk.END)
    rounds_entry.insert(0, "3")

    title_label.grid(row=0, column=0, columnspan=3, pady=20)
    ask_label.grid(row=1, column=0, columnspan=3, pady=10)
    rounds_entry.grid(row=2, column=0, columnspan=3, pady=5)
    error_label.grid(row=3, column=0, columnspan=3)
    start_button.grid(row=4, column=0, columnspan=3, pady=15)


def start_game():
    global total_rounds, current_round, score, cpu_score
    try:
        n = int(rounds_entry.get())
        if n < 1:
            raise ValueError
    except ValueError:
        error_label.config(text="⚠ Please enter a valid number (1 or more).")
        return

    total_rounds = n
    current_round = 0
    score = 0
    cpu_score = 0
    show_play_screen()


start_button.config(command=start_game)


# Screen 2: Play
def show_play_screen():
    global current_round
    current_round += 1
    hide_all()

    round_label.config(text=f"Round {current_round} of {total_rounds}")
    score_label.config(text=f"Score: {score} / {cpu_score}")

    round_label.grid(row=0, column=0, columnspan=3, pady=(20, 5))
    score_label.grid(row=1, column=0, columnspan=3, pady=5)
    choose_label.grid(row=2, column=0, columnspan=3, pady=10)
    rock_button.grid(row=3, column=0, padx=10, pady=10)
    paper_button.grid(row=3, column=1, padx=10, pady=10)
    scissors_button.grid(row=3, column=2, padx=10, pady=10)


def player_chose(player_choice):
    computer_choice = choices[randint(0, 2)]
    if player_choice == computer_choice:
        outcome = "tie"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        outcome = "win"
    else:
        outcome = "lose"

    show_result_screen(player_choice, computer_choice, outcome)


rock_button.config(command=lambda: player_chose("rock"))
paper_button.config(command=lambda: player_chose("paper"))
scissors_button.config(command=lambda: player_chose("scissors"))


# Screen 3: Round result
def show_result_screen(player_choice, computer_choice, outcome):
    global score, cpu_score
    hide_all()

    you_chose_label.config(text=f"You chose:      {player_choice.upper()}")
    cpu_chose_label.config(text=f"Computer chose: {computer_choice.upper()}")

    if outcome == "win":
        score += 1
        result_label.config(text="🎉 You win this round!", fg="lime green")
    elif outcome == "lose":
        cpu_score += 1
        result_label.config(text="💀 You lost this round!", fg="red")
    else:
        result_label.config(text="🤝 It's a tie!", fg="yellow")

    round_label.config(text=f"Round {current_round} of {total_rounds}")
    score_label.config(text=f"Score: {score} / {cpu_score}")

    round_label.grid(row=0, column=0, columnspan=3, pady=(20, 5))
    score_label.grid(row=1, column=0, columnspan=3, pady=5)
    you_chose_label.grid(row=2, column=0, columnspan=3, pady=(15, 2))
    cpu_chose_label.grid(row=3, column=0, columnspan=3, pady=(2, 10))
    result_label.grid(row=4, column=0, columnspan=3, pady=10)

    if current_round == total_rounds:
        continue_button.config(text="🏁 See Final Results", command=show_final_screen)
    else:
        continue_button.config(text="▶ Continue", command=show_play_screen)

    continue_button.grid(row=5, column=0, columnspan=3, pady=15)


# Screen 4: Final results
def show_final_screen():
    hide_all()

    if score > cpu_score:
        final_result_label.config(text="🏆 You won overall!", fg="lime green")
    elif cpu_score > score:
        final_result_label.config(text="🤖 CPU won overall!", fg="red")
    else:
        final_result_label.config(text="🤝 Overall tie!", fg="yellow")

    final_score_label.config(
        text=f"You: {score}  |  CPU: {cpu_score}  |  Ties: {total_rounds - score - cpu_score}"
    )

    final_title.grid(row=0, column=0, columnspan=3, pady=(20, 5))
    final_score_label.grid(row=1, column=0, columnspan=3, pady=10)
    final_result_label.grid(row=2, column=0, columnspan=3, pady=10)
    play_again_button.grid(row=3, column=0, columnspan=2, pady=15, padx=10)
    quit_button.grid(row=3, column=2, pady=15, padx=10)


play_again_button.config(command=show_setup_screen)
# Start the app
show_setup_screen()
window.mainloop()
