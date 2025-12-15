import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("350x450")
        self.root.resizable(False, False)

        self.expression = ""
        self.history = []

        self.create_widgets()

    def create_widgets(self):
        self.entry = tk.Entry(self.root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
        self.entry.pack(fill="x", padx=10, pady=10)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '%', '+',
            '^', 'C', '=', 'H'
        ]

        row = 0
        col = 0
        for btn in buttons:
            tk.Button(
                btn_frame, text=btn, width=6, height=2,
                font=("Arial", 14),
                command=lambda b=btn: self.on_click(b)
            ).grid(row=row, column=col, padx=5, pady=5)

            col += 1
            if col == 4:
                row += 1
                col = 0

    def on_click(self, char):
        try:
            if char == 'C':
                self.expression = ""
                self.entry.delete(0, tk.END)

            elif char == '=':
                result = eval(self.expression.replace('^', '**'))
                self.history.append(f"{self.expression} = {result}")
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
                self.expression = str(result)

            elif char == 'H':
                self.show_history()

            else:
                self.expression += char
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, self.expression)

        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.expression = ""
            self.entry.delete(0, tk.END)

        except Exception:
            messagebox.showerror("Error", "Invalid Input")
            self.expression = ""
            self.entry.delete(0, tk.END)

    def show_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("300x300")

        text = tk.Text(history_window, font=("Arial", 12))
        text.pack(fill="both", expand=True)

        for item in self.history:
            text.insert(tk.END, item + "\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
