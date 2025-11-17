import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('data/diem_sinhvien.xlsx')
df = df.dropna()
df['Điểm TB'] = df[['Điểm GK', 'Điểm CK']].mean(axis=1)
df['Kết quả'] = df['Điểm TB'].apply(lambda x: 'Qua' if x >= 5 else 'Rớt')

plt.figure(figsize=(8,5))
plt.bar(df['Họ tên'], df['Điểm TB'], color='skyblue')
plt.title('Phân bố điểm trung bình')
plt.xlabel('Sinh viên')
plt.ylabel('Điểm trung bình')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('output/bieu_do_cot.png')
plt.close()

plt.figure(figsize=(6,6))
ketqua = df['Kết quả'].value_counts()
plt.pie(ketqua, labels=ketqua.index, autopct='%1.1f%%', startangle=90, colors=['lightgreen', 'salmon'])
plt.title('Tỷ lệ sinh viên qua / rớt')
plt.axis('equal')
plt.savefig('output/bieu_do_tron.png')
plt.close()

df.to_excel('output/ket_qua.xlsx', index=False)
