import tkinter as tk
import random
import string


# keygen func
def generate_key():
    word = entry.get().upper()
    if len(word) != 6:
        key_label.config(text="wrong len")
        return

    block1 = "".join(random.sample(word, 3))
    digits = [str((ord(c) - 64) % 10) for c in word]
    block2 = "".join(digits)[:6]
    block3 = "".join(random.sample(word, 3))
    key = f"{block1}-{block2}-{block3}"
    key_label.config(text=key)


# wndw
root = tk.Tk()
root.title("khm")
root.geometry("500x600")

# png bg
bg_photo = tk.PhotoImage(file="spidaik.png")  # PNG картинка рядом с файлом
canvas = tk.Canvas(root, width=500, height=300)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# input window
entry = tk.Entry(root, font=("Arial", 14))
canvas.create_window(250, 50, window=entry)

# generate button
button = tk.Button(root, text="generate key", command=generate_key)
canvas.create_window(250, 100, window=button)

# output
key_label = tk.Label(root, text="", font=("Arial", 16), bg="green")
canvas.create_window(250, 180, window=key_label)

root.mainloop()