import tkinter as tk
from tkinter import messagebox
w = tk.Tk()
w.title("Denomination calculator")
w.geometry("400x300")
w.configure(bg = "lightblue")
def top_wind():
    top = tk.Toplevel(w)
    top.title("Calculator")
    top.geometry("350x250")
    top.configure(bg = "lightgrey")
    tk.Label(top,text = "Enter amount",bg = "lightgrey").pack()
    entry = tk.Entry(top)
    entry.pack()
    result = tk.Label(top,text = "",bg = "lightgrey")
    result.pack()
    def calculate():
        try:
            amount = int(entry.get())
            n1 = amount//2000
            amount%= 2000
            n2 = amount//500
            amount%=500
            n3 = amount//100
            result.config(text = f"2000:{n1}\n500:{n2}\n100:{n3}")
        except:
            messagebox.showerror("Error","Enter valid number")
    tk.Button(top,text = "calculate",command=calculate,bg="brown",fg = "white").pack(pady= 10)
def msg():
    if messagebox.askokcancel("confirm","start calculation"):
        top_wind()
tk.Label(w,text = "denominaton counter ",bg = "lightblue").pack(pady = 20)
tk.Button(w, text = "start",command = msg).pack()
w.mainloop()