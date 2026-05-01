import tkinter as tk
from tkinter import messagebox
import math

def click(char):
    entry.insert(tk.END, char)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        allowed = "0123456789+-*/(). "
        for ch in expression:
            if ch not in allowed:
                messagebox.showerror("Ошибка", f"Недопустимый символ: '{ch}'\nРазрешены только цифры, +, -, *, /, (, ), .")
                return

        if "/0" in expression or "/ 0" in expression:
            messagebox.showerror("Ошибка", "Деление на ноль запрещено!")
            return

        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))

    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Деление на ноль!")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Неверное выражение\n{e}")

def apply_fn():
    try:
        expression = entry.get().strip()
        if not expression:
            messagebox.showwarning("Предупреждение", "Сначала введите число!")
            return

        for ch in expression:
            if ch.isalpha():
                messagebox.showerror("Ошибка", "Обнаружена буква!\nВведите только число.")
                return

        x = float(expression)

        if x / 10 < 0:
            messagebox.showerror("Ошибка", "Корень из отрицательного числа!\nx/10 должно быть >= 0")
            return

        result = math.sqrt(x / 10) * 20
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
# допустим добавили обработку ошибок сейчас
    except ValueError:
        messagebox.showerror("Ошибка", "Некорректное число!\nИспользуйте точку, например: 23.5")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Что-то пошло не так:\n{e}")

# Окно
root = tk.Tk()
root.title("Калькулятор (вар. 21)")
root.geometry("350x480")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 18), justify="right", bd=8)
entry.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=5, pady=10)

# Кнопки: текст, строка, колонка
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3), ('C', 1, 4),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3), ('(', 2, 4),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3), (')', 3, 4),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3), ('Fn', 4, 4),
]

for (text, row, col) in buttons:
    if text == 'C':
        btn = tk.Button(root, text=text, font=("Arial", 12), bg="#faa", command=clear)
    elif text == '=':
        btn = tk.Button(root, text=text, font=("Arial", 12), bg="lightblue", command=calculate)
    elif text == 'Fn':
        btn = tk.Button(root, text=text, font=("Arial", 12), bg="lightgreen", command=apply_fn)
    else:
        btn = tk.Button(root, text=text, font=("Arial", 12), command=lambda t=text: click(t))
    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

for i in range(5):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)

root.mainloop()