import streamlit as st

st.set_page_config(
    page_title="О разработчике",
    layout="wide"
)

st.title("Информация о разработчике")
st.markdown("---")

col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    st.image("images/author.jpg")

with col2:
    st.header("Автор:")
    st.subheader("Катаев Егор Михайлович")
    st.subheader("МО-231")

with col3:
    st.header("Тема РГР:")
    st.subheader("Разработка Web-приложения (дашборда) для инференса (вывода) моделей ML и анализа данных")