
import tkinter as tk
import random

def play(user_choice):
    computer = random.choice([-1, 0, 1])
    dictionary = {-1: "Rock", 0: "Paper", 1: "Scissors"}
    result = ""
    if user_choice not in dictionary:
        result = "Invalid input! Please choose Rock, Paper, or Scissors."
    else:
        user_text = f"You chose: {dictionary[user_choice]}"
        comp_text = f"Computer chose: {dictionary[computer]}"
        if user_choice == computer:
            outcome = "It's a tie!"
        elif (user_choice == -1 and computer == 1) or (user_choice == 0 and computer == -1) or (user_choice == 1 and computer == 0):
            outcome = "You win!"
        else:
            outcome = "Computer wins!"
        result = f"{user_text}\n{comp_text}\n{outcome}"
    result_label.config(text=result)

root = tk.Tk()
root.title("Rock Paper Scissors Game")

tk.Label(root, text="Welcome to Rock Paper Scissors game!", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="Rock", width=10, command=lambda: play(-1)).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Paper", width=10, command=lambda: play(0)).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Scissors", width=10, command=lambda: play(1)).grid(row=0, column=2, padx=5)

result_label = tk.Label(root, text="", font=("Arial", 12), pady=20)
result_label.pack()

tk.Button(root, text="Quit", command=root.destroy).pack(pady=10)

root.mainloop()