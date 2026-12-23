
import tkinter as tk
from tkinter import filedialog

window = tk.Tk()
window.title("Letter Writing Application")
window.geometry("800x600")

def open_letter():
    filepath = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
    if filepath:
        with open(filepath, "r") as file:
            text_area.delete("1.0", tk.END)
            text_area.insert("1.0", file.read())
        window.title(filepath)

def save_letter():
    filepath = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if filepath:
        with open(filepath, "w") as file:
            file.write(text_area.get("1.0", tk.END))
        window.title(filepath)

window.rowconfigure(0, weight=1)
window.columnconfigure(0, weight=1)

frame = tk.Frame(window)
frame.grid(row=0, column=0, sticky="nsew")

frame.rowconfigure(0, weight=1)
frame.columnconfigure(0, weight=1)

text_area = tk.Text(frame, wrap="word")
text_area.grid(row=0, column=0, sticky="nsew")

button_frame = tk.Frame(window)
button_frame.grid(row=1, column=0, sticky="ew")

open_button = tk.Button(
    button_frame,
    text="Open Letter",
    command=open_letter
)
open_button.grid(row=0, column=0, padx=10, pady=10)

save_button = tk.Button(
    button_frame,
    text="Save Letter",
    command=save_letter
)
save_button.grid(row=0, column=1, padx=10, pady=10)

window.mainloop()
