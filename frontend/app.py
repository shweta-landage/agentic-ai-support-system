import streamlit as st
import requests
import time
from fpdf import FPDF
import speech_recognition as sr
import re

# =============== EMOJI REMOVER (for PDF only) =============== #
def remove_emojis(text):
    emoji_pattern = re.compile(
        "["                      
        u"\U0001F600-\U0001F64F"  
        u"\U0001F300-\U0001F5FF"  
        u"\U0001F680-\U0001F6FF"  
        u"\U0001F1E0-\U0001F1FF"  
        u"\U00002700-\U000027BF"  
        u"\U0001F900-\U0001F9FF"  
        u"\U00002600-\U000026FF"  
        "]+", 
        flags=re.UNICODE
    )
    return emoji_pattern.sub(r'', text)


st.set_page_config(page_title="Agentic AI Call Center", page_icon="🤖", layout="wide")

# ===================== CUSTOM CSS (WhatsApp Dark Theme) ===================== #
st.markdown("""
<style>
body { background-color: #111; }

.chat-bubble-user {
    background-color: #075E54;
    color: white;
    padding: 12px 16px;
    border-radius: 12px;
    margin: 8px 0;
    float: right;
    clear: both;
    max-width: 75%;
}

.chat-bubble-bot {
    background-color: #262D31;
    color: #EAEAEA;
    padding: 12px 16px;
    border-radius: 12px;
    margin: 8px 0;
    float: left;
    clear: both;
    max-width: 75%;
}

.typing {
    color: #34B7F1;
    font-style: italic;
}
</style>
""", unsafe_allow_html=True)

# ===================== SIDEBAR ===================== #
st.sidebar.title("⚙️ Options")

menu = st.sidebar.radio(
    "Navigation:",
    ["Chat", "Agents", "Export Chat", "About"],
    index=0
)

# Voice Input Button
if st.sidebar.button("🎙 Voice Input"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.sidebar.info("Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        st.session_state["user_input"] = text
        st.sidebar.success(f"Recognized: {text}")
    except:
        st.sidebar.error("Sorry, I could not understand your voice.")

# ===================== SESSION STATE ===================== #
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# ===================== AGENTS PAGE ===================== #
if menu == "Agents":
    st.title("👥 Available Agents")

    st.write("""
    **Choose from different AI support agents:**
    - 📱 SIM Support  
    - 🌐 Internet Support  
    - 🧹 Housekeeping  
    - ⚡ Electrician  
    - 🚿 Plumber  
    - 💳 Billing  
    - 🔍 Complaint Status  
    """)
    st.stop()

# ===================== EXPORT CHAT ===================== #
if menu == "Export Chat":
    st.title("📄 Export Chat as PDF")

    if st.button("Download PDF"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        for msg in st.session_state["messages"]:
            role = "User: " if msg["role"] == "user" else "Bot: "

            clean_text = remove_emojis(msg["content"])

            pdf.multi_cell(0, 10, role + clean_text)

        pdf.output("chat_history.pdf")
        st.success("PDF saved as chat_history.pdf")

    st.stop()

# ===================== ABOUT ===================== #
if menu == "About":
    st.title("ℹ️ About This Project")
    st.write("""
    This Agentic AI Call Center is powered by:
    - Groq LLM (Llama 3.3 70B)
    - FastAPI Backend
    - Streamlit Frontend
    - Multi-Agent Routing
    - Voice Input & Typing Simulation  
    """)
    st.stop()

# ===================== MAIN CHAT PAGE ===================== #
st.title("💬 Rubika Agentic AI Chat Assistant")

st.write("### Select Agent Type:")
agent_type = st.selectbox(
    "Choose your problem category:",
    ["Auto Detect", "SIM Support", "Internet", "Housekeeping", "Electrician", "Plumber", "Billing", "Complaint Status"]
)

# ===================== INPUT BOX ===================== #
user_input = st.text_input("Type your message here:", value=st.session_state.get("user_input", ""))

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})

    with st.spinner("🤖 Bot is typing..."):
        time.sleep(1.0)

    response = requests.post("http://127.0.0.1:8000/chat", json={"query": user_input})
    bot_reply = response.json()["response"]

    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

# ===================== DISPLAY CHAT ===================== #
st.write("### Chat")

for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(f"<div class='chat-bubble-user'>🙋‍♀️ {msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bubble-bot'>🤖 {msg['content']}</div>", unsafe_allow_html=True)