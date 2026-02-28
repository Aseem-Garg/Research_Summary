@echo off
cls
echo ============================================================
echo   Research LLM with Groq API
echo ============================================================
echo.

REM API key will be read from src/Groq_API file automatically
set LLM_PROVIDER=groq

echo Using Groq API for fast processing...
echo API key will be loaded from src/Groq_API file
echo LLM Provider: %LLM_PROVIDER%
echo.
echo Starting Flask server...
echo.
echo ============================================================
echo   Server will start at: http://127.0.0.1:5001
echo   Press Ctrl+C to stop
echo ============================================================
echo.

python run.py
