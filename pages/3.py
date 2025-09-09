import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

st.set_page_config(
    page_title="Визуализация",
    layout="wide"
)

st.title("Визуализации данных")
st.markdown("---")

data = pd.read_csv("data/houses.csv")

st.header("1. Распределение цен домов")
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(data['price'], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
ax.set_xlabel('Цена дома')
ax.set_ylabel('Количество')
ax.grid(alpha=0.3)
st.pyplot(fig)

st.header("2. Корреляционная матрица")
numeric_cols = data.select_dtypes(include=[np.number]).columns
corr_matrix = data[numeric_cols].corr()
fig, ax = plt.subplots(figsize=(12, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, ax=ax)
st.pyplot(fig)

st.header("3. Ящик с усами цен по качеству дома")
fig, ax = plt.subplots(figsize=(12, 6))
data.boxplot(column='price', by='grade', ax=ax)
ax.set_xlabel('Качество дома')
ax.set_ylabel('Цена')
plt.suptitle('')
st.pyplot(fig)

st.header("4. Совместное распределение признаков")
feature1 = st.selectbox("Первый признак:", numeric_cols.tolist(), index=0)
feature2 = st.selectbox("Второй признак:", numeric_cols.tolist(), index=1)

if feature1 != feature2:
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(data[feature1], data[feature2], alpha=0.6, color='purple')
    ax.set_xlabel(feature1)
    ax.set_ylabel(feature2)
    ax.set_title(f'Совместное распределение {feature1} и {feature2}')
    ax.grid(alpha=0.3)
    st.pyplot(fig)