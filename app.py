import streamlit as st
import math

st.set_page_config(page_title="Оценка пароля", page_icon="🔐")
st.title("🔐 Измеритель надежности пароля")

def analyze_password(password):
    length = len(password)
    alphabet_power = 0
    
    # Проверяем типы символов
    if any(c.isdigit() for c in password):
        alphabet_power = alphabet_power + 10
    if any(c.islower() for c in password):
        alphabet_power = alphabet_power + 26
    if any(c.isupper() for c in password):
        alphabet_power = alphabet_power + 26
    if any(not c.isalnum() for c in password):
        alphabet_power = alphabet_power + 32
    
    if alphabet_power == 0:
        alphabet_power = 1
    
    return length, alphabet_power

def format_time(seconds):
    if seconds < 60:
        return str(round(seconds, 1)) + " секунд"
    elif seconds < 3600:
        return str(round(seconds/60, 1)) + " минут"
    elif seconds < 86400:
        return str(round(seconds/3600, 1)) + " часов"
    elif seconds < 31536000:
        return str(round(seconds/86400, 1)) + " дней"
    else:
        return str(round(seconds/31536000, 1)) + " лет"

# Ввод пароля
password = st.text_input("Введите пароль:", type="password")

# Выбор скорости
speed = st.select_slider(
    "Скорость перебора:",
    options=[1000000, 10000000, 100000000, 1000000000, 10000000000],
    value=1000000000,
    format_func=lambda x: str(x) + " поп/сек"
)

if password:
    # Анализируем
    length, alphabet = analyze_password(password)
    combinations = alphabet ** length
    time = combinations / (2 * speed)
    
    # Показываем результаты
    st.write("---")
    col1, col2 = st.columns(2)
    col1.metric("Длина", length)
    col2.metric("Алфавит", alphabet)
    st.metric("Всего комбинаций", f"{combinations:.2e}")
    
    st.write("---")
    st.subheader("Время взлома:")
    
    if time < 60:
        st.error("🔴 " + format_time(time) + " (Очень слабый!)")
    elif time < 86400:
        st.warning("🟡 " + format_time(time) + " (Средний)")
    else:
        st.success("🟢 " + format_time(time) + " (Надежный)")
        st.balloons()
else:
    st.info("Введите пароль для анализа")