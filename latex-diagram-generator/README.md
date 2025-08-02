# AI-Powered LaTeX Diagram Generator

This project uses IBM Granite Models and AI to convert natural language descriptions into TikZ code for LaTeX diagrams. Optionally, sketches can also be used (planned feature).

## 🚀 Features

- Natural language to TikZ converter
- Real-time Streamlit frontend
- Flask backend with LaTeX PDF output
- Downloadable PDF diagrams
- IBM Granite (simulated, replaceable with API)

## 📦 How to Run

### first run the command to activate the "cd latex-diagram-generator" to activate/ direct the folder to the terminal.


### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Flask backend

```bash
cd backend
python app.py
```

### 3. Run the Streamlit frontend

```bash
cd frontend
streamlit run streamlit_app.py
```

### 4. Example Input

> "Draw a flowchart with Start, Process, Decision, and End"

## 🛠️ TODOs

- Add real IBM Granite NLP integration
- Integrate OpenCV for sketch analysis
- Deploy on IBM Cloud or Hugging Face Spaces

---

Created with ❤️ for academic research and AI automation.