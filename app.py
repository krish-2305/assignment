# app.py
import streamlit as st
from crewai import Crew, Process
from config import check_api_keys
from agents_tasks import create_tasks, research_agent, use_case_agent, report_agent
from pdf_generator import generate_pdf
import requests
import json

# --- Load Lottie Animation ---
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_research = load_lottieurl("https://assets2.lottiefiles.com/packages/lf20_tno6cg2w.json")

# --- Streamlit Config ---
st.set_page_config(page_title="Research Agent", layout="wide")

# --- Custom CSS with Black Background Image ---
st.markdown("""
    <style>
    body {
        background: url("https://images.unsplash.com/photo-1557682250-33bd709cbe85?ixlib=rb-4.0.3&auto=format&fit=crop&w=1950&q=80") no-repeat center center fixed;
        background-size: cover;
    }
    .stApp {
        background: rgba(0, 0, 0, 0.85); /* semi-transparent overlay */
    }

    .stTextInput>div>div>input {
        border-radius: 30px;
        padding: 14px;
        border: 2px solid #ff4444;
        background-color: rgba(255,255,255,0.08);
        color: white;
        width: 60%;
        margin: auto;
        font-size: 16px;
        box-shadow: 0px 0px 12px rgba(255,0,0,0.5);
        transition: all 0.3s ease-in-out;
    }
    .stTextInput>div>div>input:focus {
        border: 2px solid #ff1744;
        box-shadow: 0px 0px 20px #ff1744;
    }

    .stButton>button {
        background: linear-gradient(45deg, #ff1744, #d32f2f, #b71c1c);
        color: white;
        font-weight: bold;
        border-radius: 30px;
        padding: 12px 30px;
        font-size: 16px;
        border: none;
        cursor: pointer;
        box-shadow: 0px 6px 15px rgba(255,0,0,0.5);
        transition: all 0.3s ease-in-out;
    }
    .stButton>button:hover {
        transform: scale(1.08);
        box-shadow: 0px 8px 22px rgba(255,50,50,0.7);
    }

    .title {
        text-align: center;
        font-size: 46px;
        font-weight: bold;
        color: #ff4444;
        text-shadow: 2px 2px 15px rgba(255,0,0,0.9);
    }

    .subtitle {
        text-align: center;
        color: #f0f0f0;
        font-size: 18px;
    }

    .stMarkdown a {color: #ff4c4c; font-weight: bold;}
    </style>
    """, unsafe_allow_html=True)

# --- Page Title ---
st.markdown("<div class='title'>🧠 Research Agent</div>", unsafe_allow_html=True)

# --- Animation ---
if lottie_research:
    st.components.v1.html(
        f"""
        <lottie-player 
            src='{json.dumps(lottie_research)}'  
            background='transparent'  
            speed='1'  
            style='width: 100%; height: 300px;'  
            loop autoplay>
        </lottie-player>
        <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
        """,
        height=300,
    )

st.markdown("<div class='subtitle'>Enter a company name and let the Research Agent uncover AI insights, use cases, and datasets.</div>", unsafe_allow_html=True)

# --- Input ---
company = st.text_input("", placeholder="🔍 Enter company name", label_visibility="collapsed")

# --- Generate Button ---
if st.button("🔴 Run Research Agent"):
    is_valid, error_message = check_api_keys()
    if not is_valid:
        st.error(error_message)
        st.stop()

    if company:
        with st.spinner("🔎 Researching with AI Agents..."):
            tasks = create_tasks(company)
            crew = Crew(
                agents=[research_agent, use_case_agent, report_agent],
                tasks=tasks,
                process=Process.sequential,
                verbose=False
            )
            result = crew.kickoff()

        st.success("📄 Research Report Ready!")
        st.markdown(result, unsafe_allow_html=True)

        pdf_buffer = generate_pdf(result)
        st.download_button(
            label="📥 Download Research PDF",
            data=pdf_buffer,
            file_name=f"{company}_Research_Report.pdf",
            mime="application/pdf"
        )
    else:
        st.error("⚠️ Please enter a company name.")
