@echo off
echo Launching AI-Powered LaTeX Diagram Generator...

:: Navigate to the project root
cd /d "C:\Users\krupa\Downloads\latex-diagram-generator"

:: Open backend (Flask app) in a new command prompt
start cmd /k "cd backend && python app.py"

:: Wait 5 seconds before launching frontend
timeout /t 5 > nul

:: Launch Streamlit frontend
cd frontend
streamlit run streamlit_app.py