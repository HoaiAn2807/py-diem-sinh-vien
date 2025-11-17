import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from managers.data_manager import DataManager
from managers.chart_manager import ChartManager
from ui.edit_window import EditWindow
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from managers.pdf_manager import PDFManager
from filter import thong_ke_nhanh
import webbrowser
import os

class MainApp:
    def __init__(self, username):
        self.username = username
        self.data = DataManager()
        self.root = tk.Tk()
        self.root.title(f"Phân tích điểm sinh viên - {username}")
        self.root.geometry("1000x700")
        self.build_ui()
        self.root.mainloop()

    def build_ui(self):
        top = tk.Frame(self.root)
        top.pack(pady=10)


        tk.Button(top, text="Tải dữ liệu", command=self.load_file).grid(row=0, column=0, padx=5)
        tk.Label(top, text="Điểm tối thiểu:").grid(row=0, column=1)
        self.entry_nguong = tk.Entry(top, width=8); self.entry_nguong.grid(row=0, column=2)
        tk.Button(top, text="Lọc & Nhóm", command=self.filter_score).grid(row=0, column=3)
        tk.Button(top, text="Vẽ biểu đồ", command=self.draw_chart).grid(row=0, column=4)
        tk.Button(top, text="Xuất file", command=self.export_excel).grid(row=0, column=5)
        tk.Button(top, text="Xuất PDF", command=self.export_pdf).grid(row=0, column=6)
        tk.Button(top, text="Mở PDF", command=self.open_pdf).grid(row=0, column=7)



        mid = tk.Frame(self.root)
        mid.pack(pady=8)
        tk.Button(mid, text="Đậu", command=lambda: self.show_result("Qua")).grid(row=0,column=0, padx=4)
        tk.Button(mid, text="Rớt", command=lambda: self.show_result("Rớt")).grid(row=0,column=1, padx=4)
        tk.Button(mid, text="Sửa điểm", command=self.open_edit_window).grid(row=0,column=2, padx=4)

        self.tree = ttk.Treeview(self.root, show="headings", height=15)
        self.tree.pack(fill="both", expand=True, padx=10, pady=6)

        self.label_thongke = tk.Label(self.root, text="", font=("Arial", 11, "bold"))
        self.label_thongke.pack(pady=4)

        self.frame_chart = tk.Frame(self.root)
        self.frame_chart.pack(fill="both", expand=True, padx=10, pady=6)

    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Excel files","*.xlsx")], initialdir=os.getcwd())
        if not path:
            return
        try:
            df = self.data.load_file(path)
            self.show_table(df)
            messagebox.showinfo("OK","Đã tải dữ liệu.")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở file: {e}")

    def show_table(self, data):
        for i in self.tree.get_children():
            self.tree.delete(i)
        if data.empty:
            self.tree["columns"] = []
            self.update_stats()
            return
        cols = list(data.columns)
        self.tree["columns"] = cols
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        for _, row in data.iterrows():
            self.tree.insert("", "end", values=list(row))
        self.update_stats()

    def update_stats(self):
        data = self.data.df_loc if not self.data.df_loc.empty else self.data.df
        if data.empty:
            self.label_thongke.config(text="Chưa có dữ liệu.")
            return
        tong = len(data)
        qua = (data["Kết quả"]=="Qua").sum()
        rot = (data["Kết quả"]=="Rớt").sum()
        tb = round(data["Điểm TB"].mean(),2)
        self.label_thongke.config(text=f"Tổng: {tong} | Qua: {qua} | Rớt: {rot} | TB lớp: {tb}")

    def filter_score(self):
        try:
            min_score = float(self.entry_nguong.get() or 0)
        except:
            messagebox.showerror("Lỗi", "Điểm tối thiểu phải là số.")
            return
        df = self.data.filter_score(min_score)
        self.show_table(df)

    def show_result(self, loai):
        df = self.data.df
        if df.empty:
            return
        df2 = df[df["Kết quả"]==loai]
        self.show_table(df2)

    def draw_chart(self):
        for w in self.frame_chart.winfo_children():
            w.destroy()
        data = self.data.df_loc if not self.data.df_loc.empty else self.data.df
        if data.empty:
            messagebox.showwarning("Không có dữ liệu","Hãy tải trước.")
            return
        fig = ChartManager.draw_charts(self.frame_chart, data)
        canvas = FigureCanvasTkAgg(fig, self.frame_chart)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def export_excel(self):
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "ket_qua.xlsx")
        self.data.export_excel(out)
        messagebox.showinfo("OK", f"Đã lưu: {out}")

    def open_edit_window(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Lỗi", "Hãy chọn một sinh viên.")
            return
        values = self.tree.item(selected, "values")
        cols = list(self.tree["columns"])
        try:
            idx = cols.index("Họ tên")
        except ValueError:
            messagebox.showerror("Lỗi", "Không có cột 'Họ tên'.")
            return
        ho_ten = str(values[idx]).strip()
        sv = self.data.df[self.data.df["Họ tên"].astype(str).str.strip() == ho_ten]
        if sv.empty:
            messagebox.showerror("Lỗi", "Không tìm thấy sinh viên.")
            return
        gk = float(sv["Điểm GK"].values[0])
        ck = float(sv["Điểm CK"].values[0])
        EditWindow(self.root, ho_ten, gk, ck, self.save_edit)

    def save_edit(self, name, gk, ck):
        self.data.edit_score(name, gk, ck)
        self.show_table(self.data.df)
        messagebox.showinfo("OK", f"Đã cập nhật {name}.")
    def export_pdf(self):
        data = self.data.df_loc if not self.data.df_loc.empty else self.data.df
        if data.empty:
            messagebox.showwarning("Lỗi", "Chưa có dữ liệu để xuất.")
            return
        stats = {
            "tong": len(data),
            "qua": (data["Kết quả"]=="Qua").sum(),
            "rot": (data["Kết quả"]=="Rớt").sum(),
            "tb": round(data["Điểm TB"].mean(),2)
        }
        out_path = os.path.join("output", "bao_cao.pdf")
        try:
            PDFManager.export_pdf(data, stats, out_path)
            messagebox.showinfo("OK", f"Đã xuất PDF: {out_path}")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất PDF: {e}")
    def open_pdf(self):
        path = os.path.join("output", "bao_cao.pdf")
        if not os.path.exists(path):
            messagebox.showwarning("Lỗi", "Chưa có file PDF. Hãy xuất trước.")
            return
        webbrowser.open_new(r'file://'+os.path.abspath(path))
