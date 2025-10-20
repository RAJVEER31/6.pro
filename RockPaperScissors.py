from tkinter import *
import random
import time
from tkinter import messagebox
from PIL import Image, ImageTk
import os

root = Tk()
root.title("Rock Paper Scissors Game")
root.geometry("600x400")
root.resizable(False, False)
root.configure(bg="#f0f0f0")
root.attributes('-topmost', True)
script_dir = os.path.dirname(os.path.abspath(__file__))
rock_image = ImageTk.PhotoImage(Image.open(os.path.join(script_dir, 'rock.jpg')).resize((100, 100)))
paper_image = ImageTk.PhotoImage(Image.open(os.path.join(script_dir, 'paper.jpg')).resize((100, 100)))
scissors_image = ImageTk.PhotoImage(Image.open(os.path.join(script_dir, 'scissors.png')).resize((100, 100)))
choices = ['Rock', 'Paper', 'Scissors']
user_score = 0
computer_score = 0
def play(user_choice):
    global user_score, computer_score
    computer_choice = random.choice(choices)
    result = ""
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or (user_choice == 'Paper' and computer_choice == 'Rock') or (user_choice == 'Scissors' and computer_choice == 'Paper'):
        user_score += 1
        result = "You Win!"
    else:
        computer_score += 1
        result = "Computer Wins!"
    result_label.config(text=f"You chose {user_choice}, Computer chose {computer_choice}.\n{result}")
    score_label.config(text=f"Score - You: {user_score} Computer: {computer_score}")
def reset_game():   
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    result_label.config(text="Make your choice!")
    score_label.config(text="Score - You: 0 Computer: 0")   
result_label = Label(root, text="Make your choice!", font=("Arial", 14), bg="#f0f0f0")
result_label.pack(pady=20)
score_label = Label(root, text="Score - You: 0 Computer: 0", font=("Arial", 12), bg="#f0f0f0")
score_label.pack(pady=10)   
button_frame = Frame(root, bg="#f0f0f0")
button_frame.pack(pady=20)
rock_button = Button(button_frame, image=rock_image, command=lambda: play('Rock'))
rock_button.grid(row=0, column=0, padx=10)
paper_button = Button(button_frame, image=paper_image, command=lambda: play('Paper'))
paper_button.grid(row=0, column=1, padx=10)
scissors_button = Button(button_frame, image=scissors_image, command=lambda: play('Scissors'))
scissors_button.grid(row=0, column=2, padx=10)
reset_button = Button(root, text="Reset Game", command=reset_game, bg="#ff6666", fg="white", font=("Arial", 12))
reset_button.pack(pady=10)
root.mainloop()