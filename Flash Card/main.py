BACKGROUND_COLOR = "#B1DDC6"
from tkinter import *
import pandas 
import random

data = pandas.read_csv("Flash Card Q&A.csv")
to_learn = data.to_dict(orient="records")


def next_card():
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text="Japanese")
    canvas.itemconfig(card_word, text=current_card["Japanese"])



window = Tk()
window.title("Flashy in Japanese")
window.config(padx= 50, pady= 50, bg=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526)
card_front_img = PhotoImage(file="card_front.png")
canvas.create_image(400, 263, image=card_front_img)
canvas.config(background=BACKGROUND_COLOR, highlightthickness=0)
card_title = canvas.create_text(400, 150, font=("Arial", 40, "bold"))
card_word = canvas.create_text(400, 263, font=("Arial", 35, "italic"))

canvas.grid(row=0, column=0, columnspan=2)

unknown = PhotoImage(file="wrong.png")
unknown_button = Button(image= unknown)
unknown_button.config(highlightthickness=0, bg=BACKGROUND_COLOR, command=next_card)
unknown_button.grid(row=1, column=0)


known = PhotoImage(file="right.png")
known_button = Button(image=known)
known_button.config(highlightthickness=0, bg=BACKGROUND_COLOR, command=next_card)
known_button.grid(row=1, column=1)


window.mainloop()