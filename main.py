"""Digital Clock - Tkinter GUI refreshed every second with after()."""
import tkinter as tk
import time


def update_clock():
    time_label.config(text=time.strftime("%I:%M:%S %p"))
    date_label.config(text=time.strftime("%A, %d %B %Y"))
    root.after(1000, update_clock)      # scheduled callback


root = tk.Tk()
root.title("Digital Clock")
root.configure(bg="black")
root.resizable(False, False)

time_label = tk.Label(root, font=("Consolas", 60, "bold"), fg="cyan", bg="black", padx=40, pady=10)
time_label.pack()
date_label = tk.Label(root, font=("Arial", 20), fg="white", bg="black", pady=10)
date_label.pack()

update_clock()
root.mainloop()
