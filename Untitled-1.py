
import tkinter as tk

win = tk.Tk()
win.geometry("1350x700+0+0")
win.title("Student Registration System")

title_label = tk.Label(
    win,
    text="Student Registration System",
    font=("Arial", 30, "bold"),
    border=12,
    relief=tk.GROOVE,
    bg='blue',
    foreground='yellow'
)
title_label.pack(side=tk.TOP, fill=tk.X)

win.mainloop()
