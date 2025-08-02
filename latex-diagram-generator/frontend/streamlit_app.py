import streamlit as st
import requests

st.set_page_config(page_title="AI TikZ Generator", layout="centered")

# --- Theme Toggle ---
dark_mode = st.toggle("🌗 Toggle Dark Mode")

# --- Background CSS ---
background_image = "https://c8.alamy.com/comp/BEE6YM/glowing-blue-flowchart-diagram-conceptual-background-BEE6YM.jpg"

light_mode_css = f'''
<style>
body {{
    background-image: url("{background_image}");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-position: center;
}}
.stApp {{
    background-color: rgba(255, 255, 255, 0.95);
    color: #1f3c88;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 0 15px rgba(0, 0, 0, 0.2);
}}
h1, h2, h3 {{
    color: #1f3c88;
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
}}
.stTextInput>div>div>input,
.stTextArea>div>textarea {{
    background-color: rgba(255,255,255,0.95);
    padding: 10px;
    border-radius: 8px;
    border: 1px solid #ccc;
    color: #000;
}}
.stButton>button {{
    background-color: #1f3c88;
    color: white;
    font-weight: bold;
    border-radius: 8px;
    padding: 0.6rem 1.5rem;
}}
.stButton>button:hover {{
    background-color: #163174;
}}
</style>
'''

dark_mode_css = f'''
<style>
body {{
    background-image: url("{background_image}");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-position: center;
}}
.stApp {{
    background-color: rgba(0, 0, 0, 0.85);
    color: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(255, 255, 255, 0.2);
}}
h1, h2, h3 {{
    color: #f1f1f1;
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
}}
.stTextInput>div>div>input,
.stTextArea>div>textarea {{
    background-color: rgba(255,255,255,0.2);
    padding: 10px;
    border-radius: 8px;
    border: 1px solid #555;
    color: #fff;
}}
.stButton>button {{
    background-color: #00c3ff;
    color: black;
    font-weight: bold;
    border-radius: 8px;
    padding: 0.6rem 1.5rem;
}}
.stButton>button:hover {{
    background-color: #00a6d6;
}}
</style>
'''

st.markdown(dark_mode_css if dark_mode else light_mode_css, unsafe_allow_html=True)

# --- Title ---
st.title("🧠 AI-Powered TikZ Diagram Generator")
st.markdown("Generate professional LaTeX diagrams from natural language descriptions.")

# --- Input ---
description = st.text_input("📝 Enter your diagram description", placeholder="e.g., Draw a flowchart with Start, Process, Decision, End")

# --- Button & Output ---
if st.button("🚀 Generate TikZ Code"):
    with st.spinner("Generating TikZ Code..."):
        try:
            response = requests.post("http://localhost:5000/generate", json={"description": description})
            data = response.json()
            st.success("✅ TikZ code generated successfully!")

            st.code(data['tikz_code'], language='latex')
            with open("../static/output.pdf", "rb") as f:
                st.download_button("📥 Download Output PDF", f, file_name="output.pdf", mime="application/pdf")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# --- Footer ---
st.markdown("---")
st.markdown("✨ Built with ❤️ using Python, Streamlit, and LaTeX")
