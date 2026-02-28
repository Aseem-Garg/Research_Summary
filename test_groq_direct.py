"""Direct test of Groq API."""
import os
from groq import Groq

print("=" * 60)
print("  Direct Groq API Test")
print("=" * 60)
print()

api_key = os.environ.get('GROQ_API_KEY')

if not api_key:
    print("❌ GROQ_API_KEY not set!")
    exit(1)

print(f"✅ API Key: {api_key[:10]}...{api_key[-4:]}")
print()

try:
    print("Creating Groq client...")
    client = Groq(api_key=api_key)
    print("✅ Client created")
    print()
    
    print("Making test API call...")
    print("Model: llama-3.3-70b-versatile")
    print()
    
    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": "Say hello in 5 words",
            }
        ],
        model="llama-3.3-70b-versatile",
        max_tokens=20,
        temperature=0.3,
    )
    
    result = response.choices[0].message.content
    
    print("✅ API call successful!")
    print()
    print(f"Response: {result}")
    print()
    print("=" * 60)
    print("  🎉 Groq API is working!")
    print("=" * 60)
    
except Exception as e:
    print("❌ API call failed!")
    print()
    print(f"Error: {e}")
    print()
    print("Possible issues:")
    print("  1. Invalid or expired API key")
    print("  2. No internet connection")
    print("  3. Groq service is down")
    print()
    print("Solutions:")
    print("  - Get a new API key from: https://console.groq.com/")
    print("  - Check your internet connection")
    print("  - Try again in a few minutes")
