"""Test script to verify Groq API connection."""
import os
import sys

def test_groq_connection():
    """Test if Groq API is properly configured."""
    print("=" * 60)
    print("  Groq API Connection Test")
    print("=" * 60)
    print()
    
    # Check if API key is set
    api_key = os.environ.get('GROQ_API_KEY')
    
    if not api_key:
        print("❌ ERROR: GROQ_API_KEY environment variable not set!")
        print()
        print("Please set your API key:")
        print("  Windows CMD:  set GROQ_API_KEY=your_key_here")
        print("  PowerShell:   $env:GROQ_API_KEY='your_key_here'")
        print()
        print("Get your free API key at: https://console.groq.com/")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-4:]}")
    print()
    
    # Try to import groq
    try:
        from groq import Groq
        print("✅ Groq SDK installed")
    except ImportError:
        print("❌ ERROR: Groq SDK not installed!")
        print()
        print("Install it with: pip install groq")
        return False
    
    print()
    print("Testing API connection...")
    print()
    
    # Try to make a test call
    try:
        client = Groq(api_key=api_key)
        
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": "Say 'Hello from Groq!' in exactly 5 words.",
                }
            ],
            model="llama-3.3-70b-versatile",
            max_tokens=20,
        )
        
        result = response.choices[0].message.content
        
        print("✅ API Connection Successful!")
        print()
        print(f"Test Response: {result}")
        print()
        print("=" * 60)
        print("  🎉 Groq is ready to use!")
        print("=" * 60)
        print()
        print("Next steps:")
        print("  1. Set LLM provider: set LLM_PROVIDER=groq")
        print("  2. Run application: python run.py")
        print("  3. Open browser: http://127.0.0.1:5001")
        print()
        return True
        
    except Exception as e:
        print(f"❌ ERROR: API call failed!")
        print()
        print(f"Error: {str(e)}")
        print()
        print("Possible issues:")
        print("  - Invalid API key")
        print("  - No internet connection")
        print("  - Rate limit exceeded")
        print()
        print("Get a new API key at: https://console.groq.com/")
        return False


if __name__ == "__main__":
    success = test_groq_connection()
    sys.exit(0 if success else 1)
