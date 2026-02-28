"""Debug script to check environment variables."""
import os

print("=" * 60)
print("Environment Variables Check")
print("=" * 60)
print()

groq_key = os.environ.get('GROQ_API_KEY')
llm_provider = os.environ.get('LLM_PROVIDER')

print(f"GROQ_API_KEY: {groq_key[:20] if groq_key else 'NOT SET'}...")
print(f"LLM_PROVIDER: {llm_provider or 'NOT SET'}")
print()

if groq_key:
    print("✅ API key is set")
    print(f"   Length: {len(groq_key)} characters")
    print(f"   Starts with: {groq_key[:10]}")
    print(f"   Ends with: ...{groq_key[-10:]}")
else:
    print("❌ API key is NOT set")

print()
print("Testing Groq import...")
try:
    from groq import Groq
    print("✅ Groq SDK imported successfully")
    
    if groq_key:
        print()
        print("Testing Groq client initialization...")
        try:
            client = Groq(api_key=groq_key)
            print("✅ Groq client initialized")
            
            print()
            print("Testing API call...")
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": "Say hello"}],
                model="llama-3.3-70b-versatile",
                max_tokens=10,
            )
            print("✅ API call successful!")
            print(f"   Response: {response.choices[0].message.content}")
        except Exception as e:
            print(f"❌ Error: {e}")
except ImportError as e:
    print(f"❌ Groq SDK not installed: {e}")
