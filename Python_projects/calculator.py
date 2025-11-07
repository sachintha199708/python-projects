import tkinter as tk


class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Simple Calculator")

        self.expression = ""
        self.input_text = tk.StringVar()

        # Display entry field
        self.input_field = tk.Entry(master, textvariable=self.input_text, font=('arial', 20, 'bold'), bd=5,
                                    insertwidth=4, width=14, borderwidth=4)
        self.input_field.grid(row=0, column=0, columnspan=4)

        # Button layout
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row_val = 1
        col_val = 0
        for button_text in buttons:
            if button_text == '=':
                tk.Button(master, text=button_text, font=('arial', 20, 'bold'), command=self.calculate).grid(
                    row=row_val, column=col_val, sticky="nsew")
            elif button_text == 'C':
                tk.Button(master, text=button_text, font=('arial', 20, 'bold'), command=self.clear_input).grid(
                    row=row_val, column=col_val, sticky="nsew")
            else:
                tk.Button(master, text=button_text, font=('arial', 20, 'bold'),
                          command=lambda b=button_text: self.button_click(b)).grid(row=row_val, column=col_val,
                                                                                   sticky="nsew")

            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

        # Configure grid to make buttons expand proportionally
        for i in range(5):  # 0 for entry, 1-4 for button rows
            master.grid_rowconfigure(i, weight=1)
        for i in range(4):  # columns
            master.grid_columnconfigure(i, weight=1)

    def button_click(self, char):
        self.expression += str(char)
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear_input(self):
        self.expression = ""
        self.input_text.set("")


root = tk.Tk()
calculator = Calculator(root)
root.mainloop()