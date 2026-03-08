import tkinter

window = tkinter.Tk()
window.title("My GUI Program")
window.minsize(width=500, height=500)

label = tkinter.Label(text="Label")
label.grid(column=0, row=0)

button = tkinter.Label(text="Button")
button.grid(column=1, row=1)

new_button = tkinter.Label(text="new Button")
new_button.grid(column=2, row=0)

entry = tkinter.Label(text="Entry")
entry.grid(column=3, row=3)

window.mainloop()