import streamlit as st
import re
import random

st.set_page_config(page_title="Nerdi", page_icon="🌿", layout="wide")

# Custom Green Aesthetic (Deep green, light green, white, black)
st.markdown("""
    <style>
    .stApp { background-color: #F2FBF6; color: #111827; }
    section[data-testid="stSidebar"] { background-color: #D4EFDF; }
    .stButton>button {
        background-color: #145A32;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover { background-color: #0B3D2E; color: white; }
    </style>
""", unsafe_allow_html=True)

BAD_WORDS = {"cheat", "hack", "violent", "weapon", "drugs", "hate", "kill", "stupid"}

# --- LEFT SIDEBAR MENU (Matches your sketch) ---
with st.sidebar:
    st.title("🌿 EcoTutor AI")
    subject = st.selectbox("1. Subject", ["Math", "Science", "English"])

    with st.expander("⚙️ Setting", expanded=False):
        st.write("- **Language:** Bot answers will be in English")
        reply_mode = st.radio("- **Performance:**", ["Fast (< 1s)", "Step-by-Step Detailed"])

    st.subheader("2. Guide")
    st.info(
        "**How it teaches:** Breaks down Math, Science, and English step by step.\n\n"
        "**How to use it:** Choose a subject above, upload homework if needed, and type your question.\n\n"
        "**What it does:** Shows math symbols (√, ², π), science analogies, and FANBOYS / PEEL rules."
    )

    uploaded_file = st.file_uploader("3. Upload Homework Image", type=["png", "jpg", "jpeg"])
    if uploaded_file:
        st.image(uploaded_file, caption="Homework Uploaded", use_container_width=True)

# --- MAIN TUTOR WORKSPACE ---
st.header(f"📚 {subject} Tutor")

# Quick Math Symbol Helper
if subject == "Math":
    st.caption("Copyable Math Symbols:  `√`   `²`   `³`   `π`   `÷`   `×`   `≤`   `≥`")
    if st.button("Generate Practice Problem"):
        a, x, b = random.randint(2, 8), random.randint(2, 9), random.randint(1, 12)
        c = a * x + b
        st.success(f"**Practice Problem:** Solve for x →  **{a}x + {b} = {c}**")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm EcoTutor AI. Ask me a Math, Science, or English question!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your homework question here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    tokens = set(re.findall(r"\b\w+\b", prompt.lower()))
    linear_match = re.search(r"(\d+)\s*x\s*\+\s*(\d+)\s*=\s*(\d+)", prompt.lower())

    if tokens & BAD_WORDS:
        reply = "⚠️ **Safety Alert:** I can only help with school-appropriate topics."
    elif subject == "Math" and linear_match:
        a, b, c = map(int, linear_match.groups())
        step1 = c - b
        ans = step1 / a
        reply = (
            f"**Step-by-Step Breakdown for `{a}x + {b} = {c}`:**\n"
            f"1. Subtract `{b}` from both sides → `{a}x = {step1}`\n"
            f"2. Divide both sides by `{a}` → **`x = {ans:g}`**"
        )
    elif subject == "Math":
        pretty = prompt.replace("sqrt", "√").replace("^2", "²").replace("^3", "³")
        reply = (
            f"**Formatted Equation:** `{pretty}`\n"
            "1. Simplify inside the square root (`√`) or parentheses first.\n"
            "2. Apply exponents (`²`) before multiplying or adding."
        )
    elif subject == "Science":
        reply = (
            "**Science Helper & Analogy:**\n"
            "- **Sunlight → Green Leaf (Chloroplast) → Glucose (Sugar) + Oxygen (O₂)**\n"
            "- *Analogy:* A leaf acts like a solar-powered kitchen that uses sunlight to turn water and CO₂ into plant food."
        )
    else:
        reply = (
            "**English Writing & Grammar Guide:**\n"
            "- **FANBOYS:** **F**or, **A**nd, **N**or, **B**ut, **O**r, **Y**et, **S**o (joins two complete sentences with a comma).\n"
            "- **PEEL Paragraph:** **P**oint → **E**vidence → **E**xplanation → **L**ink."
        )

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
