import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

# You may need to install pyperclip using: pip install pyperclip

def generate_password():
    length = int(length_var.get())

    include_upper = upper_var.get()
    include_lower = lower_var.get()
    include_digits = digits_var.get()
    include_symbols = symbols_var.get()

    if not (include_upper or include_lower or include_digits or include_symbols):
        messagebox.showwarning("Selection Error", "Please select at least one character set!")
        return

    characters = ''
    if include_upper:
        characters += string.ascii_uppercase
    if include_lower:
        characters += string.ascii_lowercase
    if include_digits:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))

    password_var.set(password)
    update_strength(password)


def update_strength(password):
    strength = "Weak"
    color = "red"

    length = len(password)
    conditions = [
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(c in string.punctuation for c in password),
    ]
    score = sum(conditions)

    if length >= 12 and score >= 3:
        strength = "Strong"
        color = "green"
    elif length >= 8 and score >= 2:
        strength = "Moderate"
        color = "orange"

    strength_label.config(text=f"Strength: {strength}", fg=color)


def copy_to_clipboard():
    pw = password_var.get()
    if pw:
        pyperclip.copy(pw)
        messagebox.showinfo("Clipboard", "Password copied to clipboard!")

# GUI Setup
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x400")
root.resizable(False, False)

tk.Label(root, text="Password Length:").pack(pady=5)
length_var = tk.StringVar(value="12")
tk.Spinbox(root, from_=4, to=64, textvariable=length_var, width=5).pack()

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase (A-Z)", variable=upper_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Lowercase (a-z)", variable=lower_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Numbers (0-9)", variable=digits_var).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Include Symbols (!@#$)", variable=symbols_var).pack(anchor='w', padx=20)

tk.Button(root, text="Generate Password", command=generate_password, bg="blue", fg="white").pack(pady=10)

password_var = tk.StringVar()
tk.Entry(root, textvariable=password_var, font=("Arial", 14), width=30, justify='center').pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack()

strength_label = tk.Label(root, text="Strength: ", font=("Arial", 12))
strength_label.pack(pady=5)

root.mainloop()

