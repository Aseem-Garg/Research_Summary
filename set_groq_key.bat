@echo off
echo ============================================================
echo   Set Groq API Key
echo ============================================================
echo.
echo Please paste your Groq API key below (it should start with gsk_)
echo.
set /p GROQ_API_KEY="Enter your API key: "
echo.
echo Setting environment variables...
set LLM_PROVIDER=groq
echo.
echo ✅ GROQ_API_KEY set: %GROQ_API_KEY:~0,10%...
echo ✅ LLM_PROVIDER set: groq
echo.
echo Testing connection...
python test_groq.py
echo.
pause
