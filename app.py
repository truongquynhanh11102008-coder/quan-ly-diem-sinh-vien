
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="🎓",
    layout="wide"
)
st.title("🎓 UNG DUNG QUAN LY DIEM SINH VIEN")
st.write("He thong tinh diem va xep loai sinh vien")
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 6, 9, 7, 6, 9, 7, 8, 9],
    "Cuoi_ky": [8, 9, 8, 9, 8, 7, 9, 8, 8, 10]
}
df = pd.DataFrame(data)
st.subheader("1. Bang diem sinh vien")
st.write("Co the chinh sua diem truc tiep trong bang.")
edited_df = st.data_editor(
    df,
    use_container_width=True,
    num_rows="dynamic"
)
edited_df["Tong_ket"] = (
    edited_df["Chuyen_can"] * 0.2
    + edited_df["Giua_ky"] * 0.3
    + edited_df["Cuoi_ky"] * 0.5
)
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"
edited_df["Xep_loai"] = edited_df["Tong_ket"].apply(xep_loai)
st.subheader("2. Ket qua hoc tap")
st.dataframe(
    edited_df.round(2),
    use_container_width=True
)
st.subheader("3. Thong ke ket qua")
col1, col2, col3 = st.columns(3)
col1.metric(
    "Diem trung binh",
    round(edited_df["Tong_ket"].mean(), 2)
)
col2.metric(
    "Diem cao nhat",
    round(edited_df["Tong_ket"].max(), 2)
)
st.subheader("3. TRA CỨU THÔNG TIN SINH VIÊN")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
col3.metric(
    "So sinh vien",
    len(edited_df)
)
if not edited_df.empty:
    st.write(
        "Sinh vien co diem cao nhat:",
        edited_df.loc[edited_df["Tong_ket"].idxmax(), "Ho_ten"]
    )
    st.write(
        "Sinh vien co diem thap nhat:",
        edited_df.loc[edited_df["Tong_ket"].idxmin(), "Ho_ten"]
    )
st.subheader("3. TRA CỨU THÔNG TIN SINH VIÊN")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
st.write(f"**Họ tên:** {sv['Ho_ten']}")
st.write(f"**Điểm chuyên cần:** {sv['Chuyen_can']}")
st.write(f"**Điểm giữa kỳ:** {sv['Giua_ky']}")
st.write(f"**Điểm cuối kỳ:** {sv['Cuoi_ky']}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")
st.subheader("4. Bieu do diem tong ket")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(
    edited_df["Ho_ten"],
    edited_df["Tong_ket"]
)
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_xlim(0, 10)
ax.set_title("DIEM TONG KET CUA SINH VIEN")
plt.tight_layout()
st.pyplot(fig)
st.success("Da hoan thanh thong ke va xep loai sinh vien!")
st.markdown("---")
st.caption("Người thực hiện: Trương Quỳnh Anh")
st.caption("MSSV: 051308000617 ")
