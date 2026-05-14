import tkinter as tk
from tkinter import messagebox
import random
import string

def password_generator():
    try:
        length=int(length_entry.get())
        if length<4:
            messagebox.showerror("Error","Enter valid length")
            return
        characters=characters_entry.get()
        digits=digits_entry.get()
        symbols=symbols_entry.get()
        

        chars=""
        if characters=='y':
            chars+=string.ascii_letters
        if digits=='y':
            chars+=string.digits
        if symbols=='y':
            chars+=string.punctuation
    
        password=""
        for i in range(length):
            password+=random.choice(chars)
        result_label.config(text=f"Password: {password}")
    except:
        messagebox.showerror("Error","enter valid password!")


root=tk.Tk()
root.title("Password Generator")
root.geometry("800x800")

tk.Label(root,text="Length Of Password",font=("Arial",18)).pack(pady=20)
length_entry=tk.Entry(root)
length_entry.pack(pady=0)

tk.Label(root,text="Include Characters in Password (y/n)",font=("Arial",18)).pack(pady=20)
characters_entry=tk.Entry(root)
characters_entry.pack(pady=0)

tk.Label(root,text="Include digits in Password (y/n)",font=("Arial",18)).pack(pady=20)
digits_entry=tk.Entry(root)
digits_entry.pack(pady=0)

tk.Label(root,text="Include Symbols in Password (y/n)",font=("Arial",18)).pack(pady=20)
symbols_entry=tk.Entry(root)
symbols_entry.pack(pady=0)

tk.Button(root,text="Generate Password",command=password_generator,font=("Arial",25)).pack(pady=20)

result_label=tk.Label(root,text="Password: ",font=("Arial",20))
result_label.pack(pady=20)








root.mainloop()