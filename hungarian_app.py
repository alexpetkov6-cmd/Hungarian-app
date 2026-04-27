import streamlit as st
import random
from gtts import gTTS
import io

# 1. Конфигурация
st.set_page_config(page_title="Унгарски Учител", page_icon="🇭🇺")

# Функция за генериране на звук
def play_sound(text, lang='hu'):
    try:
        tts = gTTS(text=text, lang=lang)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        st.audio(fp, format="audio/mp3")
    except:
        st.error("Грешка при зареждане на звука.")

# CSS за големи бутони
st.markdown("""
    <style>
    div.stButton > button:first-child {
        height: 3.5em;
        width: 100%;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
    }
    </style>""", unsafe_allow_html=True)

# Твоят речник
initial_vocabulary = {
    "tizenergy": "единадесет", "felkel": "събуждам се", "negyed": "четвърт",
    "nyitva": "отворено", "délelőtt": "сутрин", "délután": "следобяд",
    "tizenkét": "дванадесет", "mert": "защото", "gyerek": "дете",
    "fa": "дърво", "folyó": "река", "egy": "едно", "és": "и",
    "fiú": "момче", "lány": "момиче", "alma": "ябълка",
    "kicsi": "малък", "autó": "кола", "húsz": "двадесет",
    "mikor": "кога", "éjfél": "полунощ", "perc": "минута"
}

if "rechnik" not in st.session_state:
    st.session_state.rechnik = initial_vocabulary

if "test_word" not in st.session_state:
    st.session_state.test_word = random.choice(list(st.session_state.rechnik.keys()))

st.title("🇭🇺 Унгарски език")

tab1, tab2 = st.tabs(["📚 Списък", "🎯 Изпит"])

with tab1:
    st.header("Твоят речник")
    for un, bg in st.session_state.rechnik.items():
        col_word, col_audio = st.columns([3, 1])
        col_word.write(f"**{un}**: {bg}")
        # Бутонче за звук до всяка дума в списъка
        if col_audio.button("🔊", key=f"snd_{un}"):
            play_sound(un)

with tab2:
    st.header("Тествай се")
    st.subheader(f"Какво означава: **{st.session_state.test_word}**?")
    
    # Бутон за чуване на думата по време на изпит
    if st.button("📢 ЧУЙ ДУМАТА ПАК"):
        play_sound(st.session_state.test_word)
        
    user_answer = st.text_input("Твоят отговор:", key="answer_input").strip().lower()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("ПРОВЕРИ"):
            correct = st.session_state.rechnik[st.session_state.test_word].lower()
            if user_answer == correct:
                st.balloons()
                st.success("✅ БРАВО!")
            else:
                st.error(f"❌ ГРЕШКА! Вярното е: {correct}")
    
    with col2:
        if st.button("СЛЕДВАЩА"):
            st.session_state.test_word = random.choice(list(st.session_state.rechnik.keys()))
            st.rerun()
