import matplotlib.pyplot as plt

class ChartManager:
    @staticmethod
    def draw_charts(parent, df):
        """Tạo figure gồm 2 biểu đồ: cột + tròn"""

        fig = plt.Figure(figsize=(9,4))

        # ======= Biểu đồ điểm TB =======
        ax1 = fig.add_subplot(1, 2, 1)
        ax1.bar(df["Họ tên"], df["Điểm TB"])
        ax1.set_title("Điểm trung bình")
        ax1.set_xticklabels(df["Họ tên"], rotation=70, fontsize=8)

        # ======= Biểu đồ tỷ lệ Qua/Rớt =======
        ax2 = fig.add_subplot(1, 2, 2)
        kq = df["Kết quả"].value_counts()
        ax2.pie(kq, labels=kq.index, autopct="%1.1f%%", startangle=90)
        ax2.set_title("Tỉ lệ Qua / Rớt")

        fig.tight_layout()
        return fig
