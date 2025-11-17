from fpdf import FPDF
import matplotlib.pyplot as plt
import os

class PDFManager:

    FONT_FILE = "arial unicode ms.ttf"   # bắt buộc tên này

    @staticmethod
    def save_charts(df):
        os.makedirs("output", exist_ok=True)

        bar_path = "output/chart_bar.png"
        pie_path = "output/chart_pie.png"

        # Chart 1
        plt.figure(figsize=(6,4))
        plt.bar(df["Họ tên"], df["Điểm TB"])
        plt.xticks(rotation=60)
        plt.title("Điểm Trung Bình")
        plt.tight_layout()
        plt.savefig(bar_path)
        plt.close()

        # Chart 2
        plt.figure(figsize=(5,5))
        kq = df["Kết quả"].value_counts()
        plt.pie(kq, labels=kq.index, autopct="%1.1f%%")
        plt.title("Tỉ lệ Qua / Rớt")
        plt.tight_layout()
        plt.savefig(pie_path)
        plt.close()

        return bar_path, pie_path


    @staticmethod
    def export_pdf(df, stats, out_path="output/bao_cao.pdf"):

        os.makedirs("output", exist_ok=True)

        # Kiểm tra font tồn tại
        if not os.path.exists(PDFManager.FONT_FILE):
            raise FileNotFoundError(
                f"Không tìm thấy font '{PDFManager.FONT_FILE}'.\n"
                "Hãy đặt file Arial Unicode MS.ttf cạnh main.py."
            )

        bar_path, pie_path = PDFManager.save_charts(df)

        pdf = FPDF()
        pdf.add_page()

        # Đăng ký Arial Unicode MS
        pdf.add_font("ARIALUNI", "", PDFManager.FONT_FILE, uni=True)

        # ------- Title -------
        pdf.set_font("ARIALUNI", "", 18)
        pdf.cell(0, 10, "BÁO CÁO KẾT QUẢ HỌC TẬP", ln=True, align="C")
        pdf.ln(5)

        # ------- Stats -------
        pdf.set_font("ARIALUNI", "", 14)
        pdf.cell(0, 10, "I. Thống kê", ln=True)

        pdf.set_font("ARIALUNI", "", 12)
        for k, v in stats.items():
            pdf.cell(0, 8, f"- {k}: {v}", ln=True)

        pdf.ln(5)

        # ------- Table -------
        pdf.set_font("ARIALUNI", "", 14)
        pdf.cell(0, 10, "II. Bảng điểm", ln=True)

        pdf.set_font("ARIALUNI", "", 11)
        col_width = pdf.w / (len(df.columns) + 1)
        row_height = 7

        # Header
        for col in df.columns:
            pdf.cell(col_width, row_height, str(col), border=1, align="C")
        pdf.ln(row_height)

        # Rows
        for row in df.values:
            for val in row:
                pdf.cell(col_width, row_height, str(val), border=1, align="C")
            pdf.ln(row_height)

        # ------- Charts -------
        pdf.add_page()
        pdf.set_font("ARIALUNI", "", 14)
        pdf.cell(0, 10, "III. Biểu đồ phân tích", ln=True)

        pdf.image(bar_path, x=10, w=180)
        pdf.ln(6)
        pdf.image(pie_path, x=25, w=150)

        pdf.output(out_path)
