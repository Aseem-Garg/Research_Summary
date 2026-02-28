@echo off
echo ============================================================
echo   Research LLM - Starting with Groq API
echo ============================================================
echo.

REM Check if GROQ_API_KEY is set
if "%GROQ_API_KEY%"=="" (
    echo ERROR: GROQ_API_KEY environment variable is not set!
    echo.
    echo Please set your Groq API key:
    echo   set GROQ_API_KEY=your_api_key_here
    echo.
    echo Get your free API key at: https://console.groq.com/
    echo.
    pause
    exit /b 1
)

REM Set LLM provider to Groq
set LLM_PROVIDER=groq

echo Using Groq API for fast processing...
echo API Key: %GROQ_API_KEY:~0,10%...
echo.

REM Run the application
python run.py
