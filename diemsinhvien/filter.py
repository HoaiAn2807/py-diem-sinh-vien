import pandas as pd

# ================== Thống kê nhanh ==================
def thong_ke_nhanh(df):
    """Trả về thống kê nhanh của dữ liệu sinh viên"""
    if df.empty:
        return {
            "Tổng SV": 0,
            "Qua": 0,
            "Rớt": 0,
            "Điểm TB lớp": 0,
            "Cao nhất": 0,
            "Thấp nhất": 0,
            "Tỉ lệ qua (%)": 0,
            "Tỉ lệ rớt (%)": 0
        }

    tong = len(df)
    qua = (df["Kết quả"] == "Qua").sum()
    rot = (df["Kết quả"] == "Rớt").sum()
    tb_lop = round(df["Điểm TB"].mean(), 2)
    cao = round(df["Điểm TB"].max(), 2)
    thap = round(df["Điểm TB"].min(), 2)
    tile_qua = round(qua / tong * 100, 1)
    tile_rot = round(rot / tong * 100, 1)

    return {
        "Tổng SV": tong,
        "Qua": qua,
        "Rớt": rot,
        "Điểm TB lớp": tb_lop,
        "Cao nhất": cao,
        "Thấp nhất": thap,
        "Tỉ lệ qua (%)": tile_qua,
        "Tỉ lệ rớt (%)": tile_rot
    }

# ================== Lọc & Nhóm điểm ==================
def loc_nhom_diem(df, nguong=0):
    """Lọc và nhóm sinh viên theo điểm trung bình (truyền nguong từ giao diện)"""
    if df.empty:
        return pd.DataFrame()

    df_loc = df[df['Điểm TB'] >= nguong].copy()
    df_loc['Nhóm'] = pd.cut(
        df_loc['Điểm TB'],
        bins=[0, 5, 7, 8.5, 10],
        labels=['Yếu', 'TB', 'Khá', 'Giỏi']
    )
    return df_loc
