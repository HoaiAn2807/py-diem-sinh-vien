import os
import tkinter as tk
from tkinter import messagebox
import pandas as pd

class LoginSystem:
    def __init__(self, callback_success):
        
        self.callback_success = callback_success
        self.file_path = "data/users.xlsx"
        os.makedirs("data", exist_ok=True)
        # nếu file chưa có, tạo mặc định tài khoản admin
        if not os.path.exists(self.file_path):
            df = pd.DataFrame([{"username": "admin", "password": "123"}])
            df.to_excel(self.file_path, index=False)

    #  Giao diện khởi động 
    def run(self):
        self.root = tk.Tk()
        self.root.title("Hệ thống Đăng nhập")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        tk.Label(self.root, text="CHỌN CHỨC NĂNG", font=("Arial", 14, "bold")).pack(pady=20)
        tk.Button(self.root, text="Đăng nhập", command=self.mo_dang_nhap,
                  width=20, height=2, bg="#9ad0f5").pack(pady=10)
        tk.Button(self.root, text="Đăng ký tài khoản", command=self.mo_dang_ky,
                  width=20, height=2, bg="#9df5b0").pack(pady=10)
        self.root.mainloop()

    #  Cửa sổ đăng nhập 
    def mo_dang_nhap(self):
        win = tk.Toplevel(self.root)
        win.title("Đăng nhập")
        win.geometry("350x250")

        tk.Label(win, text="Tên đăng nhập:").pack(pady=5)
        entry_user = tk.Entry(win)
        entry_user.pack(pady=5)

        tk.Label(win, text="Mật khẩu:").pack(pady=5)
        entry_pass = tk.Entry(win, show="*")
        entry_pass.pack(pady=5)

        def dang_nhap():
            user = entry_user.get().strip()
            pwd = entry_pass.get().strip()
            if not user or not pwd:
                messagebox.showerror("Lỗi", "Không được để trống.")
                return
            try:
                df = pd.read_excel(self.file_path)
                # Chuẩn hóa tên cột & loại ký tự ẩn
                df.columns = [c.strip().lower() for c in df.columns]
                df["username"] = df["username"].astype(str).str.strip()
                df["password"] = df["password"].astype(str).str.strip()

                check = df[(df["username"] == user) & (df["password"] == pwd)]
                if not check.empty:
                    messagebox.showinfo("Thành công", f"Chào mừng {user}!")
                    win.destroy()
                    self.root.destroy()
                    self.callback_success(user)
                else:
                    messagebox.showerror("Lỗi", "Sai tài khoản hoặc mật khẩu.")
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể đọc file người dùng: {e}")

        tk.Button(win, text="Đăng nhập", command=dang_nhap, bg="#9ad0f5").pack(pady=10)

    # Cửa sổ đăng ký
    def mo_dang_ky(self):
        win = tk.Toplevel(self.root)
        win.title("Đăng ký tài khoản")
        win.geometry("350x300")

        tk.Label(win, text="Tên đăng nhập:").pack(pady=5)
        entry_user = tk.Entry(win)
        entry_user.pack(pady=5)

        tk.Label(win, text="Mật khẩu:").pack(pady=5)
        entry_pass = tk.Entry(win, show="*")
        entry_pass.pack(pady=5)

        tk.Label(win, text="Xác nhận mật khẩu:").pack(pady=5)
        entry_pass2 = tk.Entry(win, show="*")
        entry_pass2.pack(pady=5)

        def dang_ky():
            user = entry_user.get().strip()
            pwd = entry_pass.get().strip()
            pwd2 = entry_pass2.get().strip()

            if not user or not pwd:
                messagebox.showerror("Lỗi", "Không được để trống.")
                return
            if pwd != pwd2:
                messagebox.showerror("Lỗi", "Mật khẩu không khớp.")
                return

            try:
                if os.path.exists(self.file_path):
                    df = pd.read_excel(self.file_path)
                else:
                    df = pd.DataFrame(columns=["username", "password"])

                # Chuẩn hóa tên cột & dữ liệu
                df.columns = [c.strip().lower() for c in df.columns]
                df["username"] = df["username"].astype(str).str.strip()

                if user in df["username"].values:
                    messagebox.showerror("Lỗi", "Tên tài khoản đã tồn tại.")
                    return

                df.loc[len(df)] = [user, pwd]
                df.to_excel(self.file_path, index=False)
                messagebox.showinfo("Thành công", "Đã tạo tài khoản mới.")
                win.destroy()
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể ghi file người dùng: {e}")

        tk.Button(win, text="Tạo tài khoản", command=dang_ky, bg="#9df5b0").pack(pady=10)
