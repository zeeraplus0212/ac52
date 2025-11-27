import tkinter as tk
import random

def play_game(user_choice):
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    label_comp.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a Tie!"
        color = "blue"
    elif (user_choice == "Rock" and computer_choice == "scissors") or \
         (user_choice == "Paper" and computer_choice == "rock") or \
         (user_choice == "Scissors" and computer_choice == "paper"):
        result = "You Win!"
        color = "green"
    else:
        result = "You Lose!"
        color = "red"

    label_result.config(text=result, fg=color)


# Main Window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x300")
root.config(bg="lightcyan")

tk.Label(root, text="Choose your move:", bg="lightcyan", font=("Arial", 14)).pack(pady=10)

btn_rock = tk.Button(root, text="Rock", width=12, command=lambda: play_game("Rock"))
btn_rock.pack(pady=5)

btn_paper = tk.Button(root, text="Paper", width=12, command=lambda: play_game("Paper"))
btn_paper.pack(pady=5)

btn_scissors = tk.Button(root, text="Scissors", width=12, command=lambda: play_game("Scissors"))
btn_scissors.pack(pady=5)

label_comp = tk.Label(root, text="Computer chose: ", bg="lightcyan", font=("Arial", 12))
label_comp.pack(pady=15)

label_result = tk.Label(root, text="", bg="lightcyan", font=("Arial", 16, "bold"))
label_result.pack()

root.mainloop()