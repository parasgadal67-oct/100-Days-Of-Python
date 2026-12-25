import tkinter as tk
def add():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        result_label.config(text=f'Answer: {a + b:.2f}')
    except ValueError:
        result_label.config(text="Please Enter two Valid Numbers!")
def subtract():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        result_label.config(text=f'Answer: {a - b:.2f}' )
    except ValueError:
        result_label.config(text="Please Enter two Valid Numbers!")
def multiply():
    try: 
        a = float(entry1.get())
        b = float(entry2.get())
        result_label.config(text=f'Answer: {a * b:.2f}')
    except ValueError:
        result_label.config(text="Please Enter two Valid Numbers!")
def divide():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        result_label.config(text=f'Answer: {a / b:.2f}')
    except ValueError:
        result_label.config(text="Please Enter two Valid Numbers!")
    except ZeroDivisionError:
        result_label.config(text="Numbers Can't be Divided by zero!")
root = tk.Tk()
root.title("Calculator")
entry1 = tk.Entry(root)
entry1.pack()
entry2 = tk.Entry(root)
entry2.pack()
button_frame = tk.Frame(root)
button_frame.pack()
add_button = tk.Button(button_frame, text="+", command=add)
add_button.pack(side="left")
subtract_button = tk.Button(button_frame, text="-", command=subtract)
subtract_button.pack(side="left")
multiply_button = tk.Button(button_frame, text="*", command=multiply)
multiply_button.pack(side="left")
division_button = tk.Button(button_frame, text="/", command=divide)
division_button.pack(side="left")
result_label= tk.Label(root, text='Answer: ')
result_label.pack()
root.mainloop()