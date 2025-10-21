import streamlit as st
import requests
import time

# ----------------------------
# Backend Endpoint
# ----------------------------
import os
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000") + "/run_workflow"

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="AI Workflow Orchestrator | ISM",
    page_icon="🧭",
    layout="wide",
)

# ----------------------------
# Sidebar (Brand & Info)
# ----------------------------
with st.sidebar:
    st.image("Logo.svg",
             width=120, caption="ISM – Innovative Software & Models")
    st.markdown("### 🤖 AI Workflow Orchestrator")
    st.markdown(
        """
        Built by **ISM (Innovative Software & Models SRL)**  
        🧠 Autonomous multi-agent pipeline powered by:
        - Ollama Cloud  
        - DDGS (DuckDuckGo Search)  
        - FastAPI + Streamlit  
        """
    )
    st.divider()
    st.caption("Made with ❤️ in Cluj-Napoca · © 2025 ISM")

# ----------------------------
# Main Layout
# ----------------------------
st.title("🧭 AI Workflow Orchestrator")
st.caption("Autonomous research, reasoning and report generation using AI Agents.")
st.divider()

# ----------------------------
# Task Templates (Quick Buttons)
# ----------------------------
st.subheader("💡 Quick Start Tasks")
col1, col2, col3 = st.columns(3)
templates = [
    "Summarize the latest AI startup news in Europe",
    "Find top 3 companies in the Romanian real estate market",
    "Summarize current electric vehicle trends in Romania",
]
for i, t in enumerate(templates):
    if [col1, col2, col3][i].button(t):
        st.session_state["task_input"] = t

# ----------------------------
# Input Card
# ----------------------------
st.divider()
st.subheader("✍️ Enter Your Custom Task")
task = st.text_area(
    "What should the AI workflow research for you?",
    st.session_state.get("task_input", ""),
    height=100,
    placeholder="Example: Analyze the latest climate tech investments in Eastern Europe",
)

# ----------------------------
# Run Workflow
# ----------------------------
st.divider()
center = st.container()
with center:
    run_btn = st.button("🚀 Run Workflow", use_container_width=True, type="primary")

if run_btn:
    if not task.strip():
        st.warning("Please enter a valid task.")
    else:
        st.markdown("### 📡 Running multi-agent workflow...")
        placeholder = st.empty()
        progress = st.progress(0)

        report_text = ""
        try:
            with requests.post(BACKEND_URL, params={"task": task}, stream=True, timeout=180) as resp:
                if resp.status_code == 200:
                    for chunk in resp.iter_content(chunk_size=None, decode_unicode=True):
                        report_text += chunk
                        # Simulate smooth typing — update partial text
                        placeholder.markdown(report_text, unsafe_allow_html=True)
                        time.sleep(0.05)
                        progress.progress(min(len(report_text) / 6000, 1.0))
                    placeholder.markdown(report_text, unsafe_allow_html=True)
                    progress.progress(1.0)
                    st.success("✅ Workflow complete!")
                else:
                    st.error(f"Backend returned {resp.status_code}: {resp.text}")
        except Exception as e:
            st.error(f"Connection error: {e}")

# ----------------------------
# Footer
# ----------------------------
st.divider()
st.markdown(
    """
    <p style="text-align:center; color:gray;">
    © 2025 <b>Innovative Software & Models SRL</b> · All rights reserved.
    </p>
    """,
    unsafe_allow_html=True,
)
