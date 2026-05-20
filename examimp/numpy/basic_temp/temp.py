import tkinter as tk

window = tk.Tk()
window.title("Temperature Converter")

def convertor():
    input_text = f1.get()
    try:
        celsius = float(input_text)  # convert to float first
        result = celsius * 9/5 + 32
        label2.config(text="In Fahrenheit: " + str(round(result, 2)))
    except ValueError:
        label2.config(text="Please enter a valid number")

f1 = tk.Entry(window)
f1.pack()

b1 = tk.Button(window, text="Click Me", command=convertor)
b1.pack()

label1 = tk.Label(window, text="Temperature Converter", font=("Arial", 23))
label1.pack()

label2 = tk.Label(window, text="")
label2.pack()

window.mainloop()
