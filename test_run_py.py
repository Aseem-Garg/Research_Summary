"""Test that run.py loads Groq API key correctly."""
import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Import the load function from run.py
from run import load_groq_api_key

print("=" * 60)
print("  Testing run.py API Key Loading")
print("=" * 60)
print()

# Test loading API key
api_key = load_groq_api_key()

if api_key:
    print(f"✅ API Key loaded successfully!")
    print(f"✅ Key starts with: {api_key[:10]}...")
    print(f"✅ Key length: {len(api_key)} characters")
    print()
    
    # Set it as environment variable
    os.environ['GROQ_API_KEY'] = api_key
    os.environ['LLM_PROVIDER'] = 'groq'
    
    print("Testing Groq client initialization...")
    try:
        from src.generators.groq_client import GroqClient
        client = GroqClient()
        print(f"✅ Groq client initialized successfully!")
        print(f"✅ Current model: {client.get_current_model()}")
        print()
        print("=" * 60)
        print("  🎉 Everything works! run.py is ready!")
        print("=" * 60)
        print()
        print("Just run: python run.py")
        print()
    except Exception as e:
        print(f"❌ Error initializing Groq client: {e}")
else:
    print("❌ Could not load API key from file")
    print()
    print("Make sure src/Groq_API file exists and contains:")
    print('Groq_API: "your_key_here"')
