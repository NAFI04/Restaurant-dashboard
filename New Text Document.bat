@echo off
cd /d "C:\Users\MOHD SAIF\food-delivery-dashboard"
call venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
