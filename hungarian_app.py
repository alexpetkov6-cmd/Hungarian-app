import streamlit as st
import random

# Конфигурация на страницата
st.set_page_config(page_title="Унгарски Учител", page_icon="🇭🇺")

# CSS за големи бутони (удобни за телефон)
st.markdown("""
    <style>
    div.stButton > button:first-child {
        height: 3.5em;
        width: 100%;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        background-color: #f0f2f6;
    }
    </style>""", unsafe_allow_html=True)

# Твоят списък с думи
initial_vocabulary = {
    "tizenergy": "единадесет",
    "felkel": "събуждам се",
    "negyed": "четвърт",
    "nyitva": "отворено",
    "délelőtt": "сутрин",
    "délután": "следобяд",
    "tizenkét": "дванадесет",
    "mert": "защото",
    "gyerek": "дете",
    "fa": "дърво",
    "folyó": "река",
    "egy": "едно",
    "és": "и",
    "fiú": "момче",
    "lány": "момиче",
    "alma": "ябълка",
    "kicsi": "малък",
    "autó": "кола",
    "húsz": "двадесет",
    "mikor": "кога",
    "éjfél": "полунощ",
    "perc": "минута"
}

# Инициализиране на речника в сесията
if "rechnik" not in st.session_state:
    st.session_state.rechnik = initial_vocabulary

if "test_word" not in st.session_state:
    st.session_state.test_word = random.choice(list(st.session_state.rechnik.keys()))

st.title("🇭🇺 Унгарски език")

tab1, tab2 = st.tabs(["📚 Списък думи", "🎯 Изпит"])

with tab1:
    st.header("Всички думи в речника")
    # Показваме думите в таблица
    for un, bg in st.session_state.rechnik.items():
        st.write(f"**{un}**: {bg}")
    
    st.divider()
    st.subheader("Добави нова дума")
    new_un = st.text_input("Дума на унгарски:")
    new_bg = st.text_input("Превод на български:")
    if st.button("ДОБАВИ В СПИСЪКА"):
        if new_un and new_bg:
            st.session_state.rechnik[new_un.lower()] = new_bg.lower()
            st.success(f"Добавено: {new_un}")
            st.rerun()

with tab2:
    st.header("Тествай знанията си")
    st.subheader(f"Какво означава: **{st.session_state.test_word}**?")
    
    user_answer = st.text_input("Твоят отговор:", key="answer_input").strip().lower()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("ПРОВЕРИ"):
            correct_answer = st.session_state.rechnik[st.session_state.test_word].lower()
            if user_answer == correct_answer:
                st.balloons()
                st.success("✅ БРАВО! Точно така.")
            else:
                st.error(f"❌ ГРЕШКА! Вярното е: {correct_answer}")
    
    with col2:
        if st.button("СЛЕДВАЩА ДУМА"):
            st.session_state.test_word = random.choice(list(st.session_state.rechnik.keys()))
            st.rerun()
