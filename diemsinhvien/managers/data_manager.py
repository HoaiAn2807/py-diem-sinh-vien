# managers/data_manager.py
import pandas as pd
import os

class DataManager:
    def __init__(self):
        self.df = pd.DataFrame()
        self.df_loc = pd.DataFrame()

    def ensure_columns(self, df):
        # Chuẩn hóa tên cột phổ thông
        df = df.copy()
        df.columns = [c.strip() for c in df.columns]
        # nếu thiếu cột, tạo
        for col in ["Họ tên","Điểm GK","Điểm CK"]:
            if col not in df.columns:
                df[col] = ""
        return df

    def load_file(self, path):
        df = pd.read_excel(path).dropna(how='all')
        df = self.ensure_columns(df)
        # chuyển kiểu số nếu có
        for c in ["Điểm GK","Điểm CK"]:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
        df["Điểm TB"] = df[["Điểm GK","Điểm CK"]].mean(axis=1)
        df["Kết quả"] = df["Điểm TB"].apply(lambda x: "Qua" if x>=5 else "Rớt")
        self.df = df
        self.df_loc = pd.DataFrame()
        return self.df

    def filter_score(self, min_score):
        if self.df.empty:
            return pd.DataFrame()
        self.df_loc = self.df[self.df["Điểm TB"] >= min_score].copy()
        return self.df_loc

    def edit_score(self, ho_ten, gk, ck):
        if self.df.empty:
            return
        mask = self.df["Họ tên"].astype(str).str.strip() == ho_ten.strip()
        if not mask.any():
            return
        self.df.loc[mask, "Điểm GK"] = gk
        self.df.loc[mask, "Điểm CK"] = ck
        self.df.loc[mask, "Điểm TB"] = (gk + ck) / 2
        self.df.loc[mask, "Kết quả"] = "Qua" if (gk + ck)/2 >=5 else "Rớt"

    def export_excel(self, path):
        df = self.df_loc if not self.df_loc.empty else self.df
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        df.to_excel(path, index=False)
