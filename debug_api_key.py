"""Debug script to check API key."""
import os

print("=" * 60)
print("  API Key Debug")
print("=" * 60)
print()

api_key = os.environ.get('GROQ_API_KEY', 'NOT SET')

print(f"API Key Status: {'SET' if api_key != 'NOT SET' else 'NOT SET'}")
print(f"API Key Length: {len(api_key) if api_key != 'NOT SET' else 0}")
print(f"API Key (first 20): {api_key[:20] if api_key != 'NOT SET' else 'N/A'}")
print(f"API Key (last 10): {api_key[-10:] if api_key != 'NOT SET' else 'N/A'}")
print()

if api_key != 'NOT SET':
    # Check for spaces
    if ' ' in api_key:
        print("⚠️  WARNING: API key contains SPACES!")
        print(f"   Spaces found at positions: {[i for i, c in enumerate(api_key) if c == ' ']}")
        print()
        print("   Your key should be one continuous string without spaces.")
        print("   Please copy it again from: https://console.groq.com/")
    else:
        print("✅ API key looks good (no spaces)")
        
    # Check if it starts with gsk_
    if api_key.startswith('gsk_'):
        print("✅ API key starts with 'gsk_' (correct format)")
    else:
        print("⚠️  WARNING: API key should start with 'gsk_'")
        print(f"   Your key starts with: {api_key[:10]}")
else:
    print("❌ GROQ_API_KEY environment variable is not set!")
    print()
    print("Set it with:")
    print("  set GROQ_API_KEY=your_key_here")

print()
print("=" * 60)
