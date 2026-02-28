# Groq API Setup Guide

## Why Groq?

Groq offers the **fastest free LLM API** available:
- ⚡ **14,400 requests per day** (very generous!)
- 🚀 **300+ tokens/second** (extremely fast)
- 💰 **Completely FREE** - no credit card required
- 🔧 **OpenAI-compatible API** - easy to use
- 🤖 **Multiple models**: Llama 3.3 70B, Mixtral, Gemma

## Quick Setup (5 minutes)

### Step 1: Get Your Free API Key

1. Go to: https://console.groq.com/
2. Sign up with your email (no credit card needed)
3. Navigate to **API Keys** section
4. Click **Create API Key**
5. Copy your API key (starts with `gsk_...`)

### Step 2: Install Groq SDK

```bash
pip install groq
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

### Step 3: Set Environment Variable

**Windows (CMD):**
```cmd
set GROQ_API_KEY=your_api_key_here
set LLM_PROVIDER=groq
```

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_api_key_here"
$env:LLM_PROVIDER="groq"
```

**Linux/Mac:**
```bash
export GROQ_API_KEY=your_api_key_here
export LLM_PROVIDER=groq
```

### Step 4: Run the Application

```bash
python run.py
```

That's it! The application will now use Groq's fast API instead of downloading local models.

## Available Models

You can change the model in `src/generators/groq_client.py`:

- `llama-3.3-70b-versatile` (default) - Best for general tasks
- `llama-3.1-70b-versatile` - Alternative large model
- `mixtral-8x7b-32768` - Good for long context
- `gemma2-9b-it` - Faster, smaller model

## Rate Limits (Free Tier)

- **14,400 requests per day**
- **70,000 tokens per minute**
- No credit card required
- No hidden costs

## Comparison: Groq vs Ollama

| Feature | Groq | Ollama |
|---------|------|--------|
| Speed | ⚡ 300+ tokens/sec | 🐢 20-50 tokens/sec |
| Setup | 5 minutes | 30+ minutes |
| Downloads | None | 1-7 GB per model |
| Cost | Free (14,400/day) | Free (unlimited) |
| Internet | Required | Not required |
| Best For | Fast processing | Privacy, offline |

## Troubleshooting

### Error: "Groq API key not found"
- Make sure you set the `GROQ_API_KEY` environment variable
- Restart your terminal/command prompt after setting it

### Error: "Rate limit exceeded"
- You've hit the 14,400 requests/day limit
- Wait 24 hours or switch to Ollama temporarily

### Want to switch back to Ollama?
```bash
set LLM_PROVIDER=ollama
```

## Next Steps

1. Get your API key: https://console.groq.com/
2. Set environment variables
3. Run `python run.py`
4. Upload your research papers!

---

**Need help?** Check the [Groq documentation](https://console.groq.com/docs)
