"""Test if API key loads from file."""
from src.generators.groq_client import GroqClient

try:
    print("Testing API key loading from file...")
    client = GroqClient()
    print(f"✅ API Key loaded successfully!")
    print(f"✅ Key starts with: {client.api_key[:10]}...")
    print(f"✅ Current model: {client.get_current_model()}")
except Exception as e:
    print(f"❌ Error: {e}")
