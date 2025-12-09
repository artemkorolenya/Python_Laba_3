import tkinter as tk
from tkinter import messagebox
import random
import pygame


def generate_key():
    input_text = entry.get()
    if len(input_text) != 3 or not input_text.isdigit():
        messagebox.showerror(title="Ошибка",message= "Введите ровно 3 цифры!")
        return
    digits = [int(d) for d in input_text]
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    block1 = ''.join(random.choices(chars, k=5))
    block2 = shift_string(block1[:4], digits[0], 'right')
    block3 = shift_string(block2[:3], digits[1], 'left')
    block4 = shift_string(block3[:2], digits[2], 'right')
    final_key = f"{block1}-{block2}-{block3}-{block4}"
    key_display.delete(0, tk.END)
    key_display.insert(0, final_key)


def shift_string(text, shift_amount, direction):
    result = ""
    
    for char in text:
        shifted_char = shift_char(char, shift_amount, direction)
        result += shifted_char
    
    return result


def shift_char(char, shift_amount, direction):
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    current_index = chars.index(char)
    
    if direction == 'right':
        new_index = (current_index + shift_amount) % len(chars)
    else:  # left
        new_index = (current_index - shift_amount) % len(chars)
    
    return chars[new_index]


root = tk.Tk()
root.title("Генератор паролей")
root.geometry("600x500")
entry_label = tk.Label(root, text="Введите 3-значное число:")
entry_label.pack(pady=5)
entry = tk.Entry(root, width=10, font=("Arial", 12))
entry.pack(pady=5)
generate_btn = tk.Button(root, text="Сгенерировать ключ", command=generate_key, font=("Arial", 12))
generate_btn.pack(pady=10)
key_label = tk.Label(root, text="Сгенерированный ключ:", font=("Arial", 12))
key_label.pack(pady=5)
key_display = tk.Entry(root, width=25, font=("Arial", 14), justify='center')
key_display.pack(pady=5)
pygame.mixer.init()
pygame.mixer.music.load("Lab-3-main\8bit_music.mp3")
pygame.mixer.music.play(-1)
bg_image = tk.PhotoImage(file=
                         'Lab-3-main\pngtree-set-of-80s-computer-game-' \
                         'icons-featuring-pacman-and-ghosts-vector-png-image_8997766.png')
image_label = tk.Label(root, image=bg_image)
image_label.pack()

if __name__ == '__main__':
    root.mainloop()
