import streamlit as st
import google.generativeai as genai
from PIL import Image
from streamlit_mic_recorder import mic_recorder
import time

# ⚠️ الـ API Key بتاعك (تأكد إنه شغال وصح)
MY_API_KEY = "AIzaSyCOdFVcx0W2pdlfh5uDTq-v5DN2zD2ZfWU" 

# إعداد المكتبة بنظام الحماية
try:
    genai.configure(api_key=MY_API_KEY)
    # استخدام الموديل الخام لضمان التوافق
    model = genai.GenerativeModel('gemini-pro') 
    # ملاحظة: جيميناي برو هو الأكثر استقراراً في الربط حالياً
except Exception as e:
    st.error("مشكلة في إعدادات الذكاء الاصطناعي")

st.set_page_config(page_title="X ASSISTANT v2", layout="wide")

# --- واجهة الدخول ---
if 'initialized' not in st.session_state:
    st.markdown("<h1 style='text-align:center;'>🚀 X ASSISTANT v2</h1>", unsafe_allow_html=True)
    time.sleep(1)
    st.session_state.initialized = True

# الذاكرة
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الشات
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# القائمة الجانبية
with st.sidebar:
    st.title("⚙️ الأدوات")
    up_img = st.file_uploader("📸 ارفع صورة", type=["jpg", "png", "jpeg"])
    st.write("🎤 سجل صوتك:")
    audio = mic_recorder(start_prompt="بدء", stop_prompt="إرسال", key='mic')

# المدخلات
if prompt := st.chat_input("اسأل الحريف..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            # استخدام نظام توليد بسيط جداً لتجنب الـ 404
            if up_img:
                # للموديلات التي تدعم الصور (Vision)
                v_model = genai.GenerativeModel('gemini-pro-vision')
                img = Image.open(up_img)
                res = v_model.generate_content([prompt, img])
            else:
                res = model.generate_content(prompt)
            
            st.markdown(res.text)
            st.session_state.messages.append({"role": "assistant", "content": res.text})
        except Exception as e:
            st.error(f"⚠️ السيرفر لسه بيتدلع، جرب تمسح الـ API Key وتحطه تاني. الخطأ: {str(e)}")
              
