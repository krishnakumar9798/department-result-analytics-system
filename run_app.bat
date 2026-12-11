@echo off
title Department Result Analytics System
echo Starting Department Result Management System...
echo.

:: Move to the folder where this batch file is located
cd /d "%~dp0"

:: Activate the virtual environment
call "C:\venv\Scripts\activate.bat"

:: Run the Streamlit application
streamlit run app.py

:: Keep window open if an error occurs
pause