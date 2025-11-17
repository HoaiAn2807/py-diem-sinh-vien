import tkinter as tk
from tkinter import messagebox

class EditWindow:
    def __init__(self, parent, name, gk, ck, save_callback):
        """
        save_callback(name, gk, ck)
        """
        self.name = name
        self.save_callback = save_callback

        self.win = tk.Toplevel(parent)
        self.win.title("Sửa điểm")
        self.win.geometry("320x220")

        tk.Label(self.win, text=self.name, font=("Arial", 12, "bold")).pack(pady=8)

        tk.Label(self.win, text="Điểm GK").pack()
        self.e_gk = tk.Entry(self.win)
        self.e_gk.insert(0, str(gk))
        self.e_gk.pack(pady=4)

        tk.Label(self.win, text="Điểm CK").pack()
        self.e_ck = tk.Entry(self.win)
        self.e_ck.insert(0, str(ck))
        self.e_ck.pack(pady=4)

        tk.Button(self.win, text="Lưu", command=self.save).pack(pady=10)

    def save(self):
        try:
            gk = float(self.e_gk.get())
            ck = float(self.e_ck.get())
        except:
            messagebox.showerror("Lỗi", "Điểm phải là số.")
            return

        self.save_callback(self.name, gk, ck)
        self.win.destroy()
