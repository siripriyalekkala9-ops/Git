import tkinter as tk
import math

use_degrees = True
dark_mode = True  # start in dark mode by default

def apply_theme():
    """Switch between Light & Dark mode dynamically"""
    global dark_mode

    if dark_mode:
        # --- DARK MODE ---
        root.configure(bg="#1e1e1e")
        history_label.config(bg="#1e1e1e", fg="#aaaaaa")
        entry.config(bg="#2c2c2c", fg="white", insertbackground="white")

        colors.update({
            "numbers": "#5dade2",
            "operators": "#f7dc6f",
            "functions": "#ec7063",
            "equals": "#58d68d",
            "clear": "#e74c3c",
            "default": "#7f8c8d"
        })
    else:
        # --- LIGHT MODE ---
        root.configure(bg="#fdfdfd")
        history_label.config(bg="#fdfdfd", fg="#555555")
        entry.config(bg="#ffffff", fg="black", insertbackground="black")

        colors.update({
            "numbers": "#a3d2f2",
            "operators": "#ffe599",
            "functions": "#ffb3b3",
            "equals": "#b6f2b6",
            "clear": "#ff6666",
            "default": "#cccccc"
        })

    # Refresh all button styles
    for btn in buttons_list:
        text = btn["text"]
        if text.isdigit() or text == ".":
            btn.config(bg=colors["numbers"], fg="black")
        elif text in ["/", "*", "-", "+", "^", "%"]:
            btn.config(bg=colors["operators"], fg="black")
        elif text in ["sin", "cos", "tan", "log", "√", "π", "x!", "(", ")", "Deg/Rad"]:
            btn.config(bg=colors["functions"], fg="black")
        elif text == "=":
            btn.config(bg=colors["equals"], fg="black")
        elif text in ["C", "⌫"]:
            btn.config(bg=colors["clear"], fg="white")
        else:
            btn.config(bg=colors["default"], fg="white")
        btn.default_bg = btn["bg"]  # update hover reset


def toggle_theme():
    """Switch Light <-> Dark mode"""
    global dark_mode
    dark_mode = not dark_mode
    apply_theme()


def click(button_text):
    global use_degrees
    current = entry.get()

    if button_text == "=":
        try:
            expression = current.replace("√", "math.sqrt") \
                                .replace("π", str(math.pi)) \
                                .replace("^", "")
            result = str(eval(expression))
            history_label.config(text=current + " = " + result)
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "C":
        entry.delete(0, tk.END)
        history_label.config(text="")

    elif button_text == "⌫":
        entry.delete(len(current)-1, tk.END)

    elif button_text == "log":
        try:
            value = float(current) if current else 0
            result = str(math.log10(value))
            history_label.config(text=f"log({current}) = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "%":
        try:
            value = float(current) if current else 0
            result = str(value / 100)
            history_label.config(text=f"{current}% = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "x!":
        try:
            value = int(float(current))
            result = str(math.factorial(value))
            history_label.config(text=f"{current}! = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text in ["sin", "cos", "tan"]:
        try:
            value = float(current) if current else 0
            if use_degrees:
                value = math.radians(value)
            if button_text == "sin":
                result = str(math.sin(value))
                func = "sin"
            elif button_text == "cos":
                result = str(math.cos(value))
                func = "cos"
            elif button_text == "tan":
                result = str(math.tan(value))
                func = "tan"
            history_label.config(text=f"{func}({current}) = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "Deg/Rad":
        use_degrees = not use_degrees
        mode = "Degrees" if use_degrees else "Radians"
        history_label.config(text=f"Mode: {mode}")

    else:
        entry.insert(tk.END, button_text)


# ---------- UI ----------
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("480x640")

colors = {}
buttons_list = []

# History label
history_label = tk.Label(root, text="", anchor="e", font=("Segoe UI", 14))
history_label.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=5)

# Input field
entry = tk.Entry(root, font=("Segoe UI", 20), justify="right",
                 relief="flat", bd=5)
entry.grid(row=1, column=0, columnspan=5, sticky="nsew", padx=10, pady=10)

# Button layout
layout = [
    ["7", "8", "9", "/", "C"],
    ["4", "5", "6", "*", "√"],
    ["1", "2", "3", "-", "π"],
    ["0", ".", "=", "+", "x!"],
    ["(", ")", "log", "%", "^"],
    ["sin", "cos", "tan", "Deg/Rad", "⌫"],
]

# Hover effect
def on_enter(e): e.widget['background'] = "#555555"
def on_leave(e): e.widget['background'] = e.widget.default_bg

# Add buttons
for r, row in enumerate(layout, 2):
    for c, text in enumerate(row):
        btn = tk.Button(root, text=text, font=("Segoe UI", 14, "bold"),
                        command=lambda t=text: click(t),
                        relief="flat", bd=0, padx=10, pady=10)
        btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        buttons_list.append(btn)

# Theme toggle button
theme_btn = tk.Button(root, text="🌙/☀", font=("Segoe UI", 12, "bold"),
                      command=toggle_theme, relief="flat", bd=0, padx=10, pady=10)
theme_btn.grid(row=8, column=0, columnspan=5, sticky="nsew", padx=5, pady=10)

# Expand grid
for i in range(9):
    root.rowconfigure(i, weight=1)
for i in range(5):
    root.columnconfigure(i, weight=1)

# Apply initial theme
apply_theme()

root.mainloop()