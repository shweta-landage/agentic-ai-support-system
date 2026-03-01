🚀 Agentic AI Support System

A multi-agent AI customer support system built using Groq Llama 3.3 (70B), FastAPI, and Streamlit.
The system intelligently detects user intent and routes the query to the correct agent — just like a real call-center.

⭐ Features

✔ Multi-agent architecture
✔ Automatic intent detection (routing AI)
✔ Separate agents for 10+ support categories
✔ Small-talk agent for natural conversations
✔ FastAPI backend with session memory
✔ Streamlit frontend (WhatsApp-style UI)
✔ Chat export as PDF
✔ Voice-to-text support using microphone
✔ Groq Llama-3.3-70B model for high-speed responses

🧠 Supported Agents

📱 SIM Support Agent

🌐 Internet Issue Agent

🧹 Housekeeping Agent

⚡ Electrician Agent

🚿 Plumber Agent

💳 Billing Agent

📊 Plan Details Agent

🔄 Recharge Agent

🙂 Small Talk Agent

❓ Fallback Agent

🏗 Project Architecture
agentic_ai_support_system/
│
├── backend/
│   ├── agents/
│   │   ├── lost_sim_agent.py
│   │   ├── recharge_agent.py
│   │   ├── billing_agent.py
│   │   ├── plan_agent.py
│   │   ├── internet_agent.py
│   │   ├── housekeeping_agent.py
│   │   ├── electrician_agent.py
│   │   ├── plumber_agent.py
│   │   └── small_talk_agent.py
│   │
│   ├── router/
│   │   └── router.py      → LLM routing logic (intent detection)
│   │
│   ├── llm/
│   │   └── llm_client.py  → Groq Llama 70B model connection
│   │
│   ├── memory/
│   │   └── session.py
│   │
│   ├── utils/
│   │   └── logs.py
│   │
│   └── main.py            → FastAPI server
│
└── frontend/
    └── app.py             → Streamlit interface
⚡ Tech Stack
Component	Technology
LLM	Groq Llama-3.3-70B
Backend	FastAPI
Frontend	Streamlit
Voice Input	SpeechRecognition
Chat Export	FPDF
Routing AI	Custom LLM prompt + keyword fallback
Memory	Simple in-session storage
▶ How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/shweta-landage/agentic-ai-support-system.git
cd agentic-ai-support-system
2️⃣ Create Virtual Environment
conda create -n llm_env python=3.9
conda activate llm_env
3️⃣ Install Requirements

(If you want, I can generate a requirements.txt file)

pip install -r requirements.txt
4️⃣ Add Your Groq API Key

Create a .env file inside backend:

GROQ_API_KEY=your_key_here
5️⃣ Start FastAPI Backend
cd backend
uvicorn main:app --reload
6️⃣ Start Streamlit Frontend

Open a second terminal:

cd frontend
streamlit run app.py
📌 How Routing Works

The LLM receives this prompt:

Classify the user's message into one of the categories:
lost_sim, recharge, billing, plan_details, internet_issue,
housekeeping, electrician, plumber, small_talk, unknown.

It replies with:

{ "tool": "internet_issue" }

The backend then calls the corresponding agent.

📄 PDF Chat Export

The app generates a clean PDF by:

Removing emojis

Adding timestamps

Formatting chat bubbles into readable lines

🎥 Demo Video
([url](https://www.linkedin.com/posts/shweta7620_ai-llm-groq-activity-7433947048975974400-2taT?utm_source=share&utm_medium=member_desktop&rcm=ACoAAFgfM38BgaiQ2I2hKNu4lizKE9bfRpMaK4I))

🤝 Contributions

Feel free to fork, improve, and submit PRs!

🛠 Future Improvements

Add RAG for deeper knowledge

Add multilingual support

Add user authentication

Add database logging

Add analytics dashboard

⭐ Support

If you find this helpful, please ⭐ star the repo!
