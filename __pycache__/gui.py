import tkinter as tk
from tkinter import ttk
import re

from analyzer import check_strength

# Create Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("500x500")
root.configure(bg="#f0f4f8")

# Title
title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 20, "bold"),
    fg="darkblue",
    bg="#f0f4f8"
)

title.pack(pady=20)

# Password Label
password_label = tk.Label(
    root,
    text="Enter Password:",
    bg="#f0f4f8"
)

password_label.pack()

# Password Entry
password_entry = tk.Entry(
    root,
    width=30,
    show="*"
)

password_entry.pack(pady=10)

# Result Label
result_label = tk.Label(
    root,
    text="Strength: ",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)

result_label.pack(pady=10)

# Progress Bar
progress = ttk.Progressbar(
    root,
    length=250,
    maximum=100
)

progress.pack(pady=10)

# Details Label
details_label = tk.Label(
    root,
    text="",
    justify="left",
    bg="#f0f4f8"
)

details_label.pack()

# Suggestions Label
suggestion_label = tk.Label(
    root,
    text="",
    fg="blue",
    justify="left",
    bg="#f0f4f8"
)

suggestion_label.pack(pady=10)

# Analyze Function
def analyze():

    password = password_entry.get()

    strength = check_strength(password)

    colors = {
        "Weak": "red",
        "Medium": "orange",
        "Strong": "green"
    }

    result_label.config(
        text=f"Strength: {strength}",
        fg=colors.get(strength, "black")
    )

    progress["value"] = min(len(password) * 8, 100)

    uppercase = any(c.isupper() for c in password)
    lowercase = any(c.islower() for c in password)
    number = any(c.isdigit() for c in password)
    special = bool(re.search(r'[^A-Za-z0-9]', password))

    details = f"""
Uppercase : {'✓' if uppercase else '✗'}
Lowercase : {'✓' if lowercase else '✗'}
Numbers   : {'✓' if number else '✗'}
Special   : {'✓' if special else '✗'}
"""

    details_label.config(text=details)

    tips = []

    if len(password) < 12:
        tips.append("Use at least 12 characters")

    if not uppercase:
        tips.append("Add uppercase letters")

    if not number:
        tips.append("Add numbers")

    if not special:
        tips.append("Add special characters")

    if len(tips) == 0:
        suggestion_label.config(
            text="Good Password!"
        )
    else:
        suggestion_label.config(
            text="\n".join(tips)
        )

# Analyze Button
analyze_btn = tk.Button(
    root,
    text="Analyze",
    command=analyze,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)

analyze_btn.pack(pady=10)

# START WINDOW
root.mainloop()