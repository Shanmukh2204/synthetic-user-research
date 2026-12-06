import os
import streamlit as st
from generator import generate_personas, simulate_reaction

st.set_page_config(page_title="Synthetic User Research", layout="wide")
st.title("AI Synthetic User Research Simulator")

if "GEMINI_API_KEY" in st.secrets and not os.environ.get("GEMINI_API_KEY"):
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]

segment = st.text_input("Target user segment", "B.Tech students applying for tech and analyst roles")
count = st.slider("Number of synthetic users", min_value=2, max_value=10, value=4)
question = st.text_area(
    "Product concept or research question",
    "What makes you skip or complete an online application or product onboarding flow?",
)

if st.button("Run Simulation"):
    with st.spinner("Generating personas and collecting reactions..."):
        personas, fallback_notice = generate_personas(segment, count=count)
        if fallback_notice:
            st.warning(fallback_notice)
        demo_mode = fallback_notice is not None
        for p in personas:
            with st.expander(f"{p.name} — {p.role} (Age {p.age})", expanded=True):
                st.write(f"**Pain point:** {p.pain_point}")
                st.write(f"**Skepticism:** {p.skepticism}")
                st.write("**Response:**")
                st.write(simulate_reaction(p, question, demo_mode=demo_mode))
