import streamlit as st
import joblib

# Load mô hình
vectorizer = joblib.load("vectorizer.jb")
model = joblib.load("model.jb")

# Config page
st.set_page_config(
    page_title="Bảo Vệ Thông Tin",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS custom màu xanh lá
st.markdown("""
    <style>
    .stApp {
        background-color: #f5fff5;
    }
    .title {
        color: #006400;
        text-align: center;
        font-size: 36px;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: #228B22;
        font-size: 18px;
        margin-bottom: 30px;
    }
    .stTextArea textarea {
        border: 2px solid #228B22;
        border-radius: 10px;
    }
    .stButton>button {
        background-color: #228B22;
        color: white;
        border-radius: 10px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #006400;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">Bảo Vệ Thông Tin</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Kiểm tra tin tức nhanh chóng – Phân biệt thật giả</div>', unsafe_allow_html=True)

# Input
inputn = st.text_area("Nhập tin tức cần kiểm tra:", "")

# Button check
if st.button("Kiểm tra"):
    if inputn.strip():
        transform_input = vectorizer.transform([inputn])
        prediction = model.predict(transform_input)

        if prediction[0] == 1:
            st.success("Đây là tin THẬT.")
        else:
            st.error("Đây là tin GIẢ.")
    else:
        st.warning("Vui lòng nhập nội dung tin tức để phân tích.")
