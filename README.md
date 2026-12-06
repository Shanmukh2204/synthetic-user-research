# AI Synthetic User Research Simulator

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://synthetic-user-research-k6ify2bjiytwchozwtieev.streamlit.app/)

Generate realistic, skeptical synthetic user personas to test product concepts, onboarding flows, and research questions on demand.

## Features
- **Dynamic Persona Generation:** Creates tailored user profiles with realistic pain points and adoption skepticism for any target segment.
- **In-Character Simulation:** Evaluates product concepts or research questions from each persona's perspective.
- **Resilient Execution:** Supports live Google Gemini (`gemini-2.5-flash`) generation with automatic Demo Mode fallback when an API key is unavailable.

## Tech Stack
- **Frontend:** Streamlit
- **AI & Validation:** Google GenAI SDK (`google-genai`), Pydantic
- **Language:** Python
