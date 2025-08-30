import tkinter as tk
from tkinter import messagebox

def from_celsius(*args):
    try:
        c = float(celsius_var.get())
        fahrenheit_var.set(f"{(c * 9/5) + 32:.2f}")
        kelvin_var.set(f"{c + 273.15:.2f}")
    except ValueError:
        if celsius_var.get() != "":
            messagebox.showerror("Error", "Ingrese un numero valido")

def from_fahrenheit(*args):
    try:
        f = float(fahrenheit_var.get())
        c = (f - 32) * 5/9
        celsius_var.set(f"{c:.2f}")
        kelvin_var.set(f"{c + 273.15:.2f}")
    except ValueError:
        if fahrenheit_var.get() != "":
            messagebox.showerror("Error", "Ingrese un numero valido")

def from_kelvin(*args):
    try:
        k = float(kelvin_var.get())
        c = k - 273.15
        celsius_var.set(f"{c:.2f}")
        fahrenheit_var.set(f"{(c * 9/5) + 32:.2f}")
    except ValueError:
        if kelvin_var.get() != "":
            messagebox.showerror("Error", "Ingrese un numero valido")

def limpiar():
    celsius_var.set("")
    fahrenheit_var.set("")
    kelvin_var.set("")

root = tk.Tk()
root.title("Conversor de Temperaturas")

celsius_var = tk.StringVar()
fahrenheit_var = tk.StringVar()
kelvin_var = tk.StringVar()

# Eventos en tiempo real
celsius_var.trace_add("write", from_celsius)
fahrenheit_var.trace_add("write", from_fahrenheit)
kelvin_var.trace_add("write", from_kelvin)

tk.Label(root, text="Celsius").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=celsius_var).grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Fahrenheit").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=fahrenheit_var).grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Kelvin").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=kelvin_var).grid(row=2, column=1, padx=10, pady=5)

tk.Button(root, text="Limpiar", command=limpiar).grid(row=3, column=0, pady=10)
tk.Button(root, text="Salir", command=root.quit).grid(row=3, column=1, pady=10)

root.mainloop()

