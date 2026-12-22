
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và xếp loại sinh viên")

# Dữ liệu minh họa: bạn có thể thay bằng tên và điểm thực tế
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 8, 8, 10],
    "Giua_ky":    [7, 8, 6, 9, 8, 6, 9, 7, 8, 9],
    "Cuoi_ky":    [8, 9, 7, 9, 8, 7, 8, 8, 9, 10]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết: 20% chuyên cần, 30% giữa kỳ, 50% cuối kỳ
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("1. BẢNG ĐIỂM SINH VIÊN")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_diem, use_container_width=True, hide_index=True)

st.subheader("2. THỐNG KÊ KẾT QUẢ")
diem_tb = df["Tong_ket"].mean()
diem_cao = df["Tong_ket"].max()
diem_thap = df["Tong_ket"].min()
sv_cao = df[df["Tong_ket"] == diem_cao]["Ho_ten"].tolist()
sv_thap = df[df["Tong_ket"] == diem_thap]["Ho_ten"].tolist()
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f"{diem_cao:.2f}")
c3.metric("Điểm thấp nhất", f"{diem_thap:.2f}")
c4.metric("Sinh viên đạt (≥ 5)", so_sv_dat)

st.write("Sinh viên có điểm cao nhất:", ", ".join(sv_cao))
st.write("Sinh viên có điểm thấp nhất:", ", ".join(sv_thap))

st.subheader("3. TRA CỨU THÔNG TIN SINH VIÊN")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write(f"**Họ tên:** {sv['Ho_ten']}")
st.write(f"**Điểm chuyên cần:** {sv['Chuyen_can']}")
st.write(f"**Điểm giữa kỳ:** {sv['Giua_ky']}")
st.write(f"**Điểm cuối kỳ:** {sv['Cuoi_ky']}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.markdown("---")
st.caption("Người thực hiện: Trương Quỳnh Anh")
st.caption("MSSV: 051308000617 ")
