import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(
    page_title="Предсказание",
    layout="wide"
)

def load_model(model_name):
    return joblib.load(f'models/{model_name}.pkl')

st.title("Предсказание стоимости дома")
st.markdown("---")

models_list = {
    "Бэггинг": "bagging_regressor_model",
    "Бустинг": "gradient_boosting_model",
    "Линейная регрессия": "linear_regression_model",
    "Полиномиальная регрессия": "poly_regression_degree_2",
    "Стакинг": "stacking_regressor_model",
    "Линейная с регуляризацией": "ridge_regression_model"
}

input_method = st.radio("Способ ввода данных:", ["Ручной ввод", "Загрузка CSV файла"])

if input_method == "Ручной ввод":
    st.header("Введите параметры дома")
    
    col1, col2 = st.columns(2)
    
    with col1:
        bedrooms = st.slider("Количество спален", 0, 5, 2)
        bathrooms = st.slider("Количество ванных комнат", 0, 5, 1)
        floors = st.slider("Количество этажей", 1, 3, 1)
        grade = st.slider("Качество дома", 4, 10, 7)
    
    with col2:
        house_age = st.slider("Возраст дома (лет)", 1, 50, 10)
        sqmt_living = st.slider("Жилая площадь (кв.м)", 65, 600, 100)
        sqmt_lot = st.slider("Площадь участка (кв.м)", 100, 5000, 500)
    
    input_data = pd.DataFrame([{
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'floors': floors,
        'grade': grade,
        'house_age': house_age,
        'sqmt_living': sqmt_living,
        'sqmt_lot': sqmt_lot
    }])
else:
    st.header("Загрузите CSV файл с данными")
    uploaded_file = st.file_uploader("Выберите CSV файл", type="csv")
    
    if uploaded_file is not None:
        try:
            input_data = pd.read_csv(uploaded_file)
            st.success("Файл загружен")
            st.dataframe(input_data.head())
            required_columns = ['bedrooms', 'bathrooms', 'floors', 'grade', 
                                'house_age', 'sqmt_living', 'sqmt_lot']
            
            missing_columns = [col for col in required_columns if col not in input_data.columns]
            if missing_columns:
                st.error(f"Отсутствуют необходимые колонки: {missing_columns}")
                
        except Exception as e:
            st.error(f"Ошибка чтения файла: {str(e)}")

st.header("Выберите модель для предсказания")
selected_model = st.selectbox("Модель ML:", list(models_list.keys()))

if st.button("Получить предсказание", type="primary"):
    with st.spinner("Загрузка модели и вычисление предсказания..."):
        model = load_model(models_list[selected_model])
        
        if model is not None:
            try:
                prediction = model.predict(input_data)
                
                if len(prediction) == 1:
                    price = prediction[0]
                    st.metric(
                        label="Предсказанная стоимость дома",
                        value=f"${price:,.2f}",
                    )
                    st.metric(
                        label="Предсказанная стоимость дома в рублях",
                        value=f"₽{price*80:,.2f}",
                    )
                    
                else:
                    st.subheader("Результаты предсказаний")
                    results_df = input_data.copy()
                    results_df['predicted_price'] = prediction
                    results_df['predicted_price'] = results_df['predicted_price'].apply(lambda x: f"${x:,.2f}")
                    
                    st.dataframe(results_df)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Средняя цена", f"${np.mean(prediction):,.2f}")
                    with col2:
                        st.metric("Минимальная цена", f"${np.min(prediction):,.2f}")
                    with col3:
                        st.metric("Максимальная цена", f"${np.max(prediction):,.2f}")
                        
            except Exception as e:
                st.error(f"Ошибка при выполнении предсказания: {str(e)}")