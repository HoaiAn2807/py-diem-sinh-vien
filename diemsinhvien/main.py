# main.py
from login import LoginSystem
from ui.main_app import MainApp
import os

def start_app():
    # đảm bảo thư mục cần thiết tồn tại
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    # khởi chạy login, khi đăng nhập thành công sẽ gọi MainApp(username)
    LoginSystem(lambda username: MainApp(username)).run()

if __name__ == "__main__":
    start_app()
