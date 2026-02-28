# Research LLM - Free Alternatives to AWS Bedrock

## 💰 Current Cost Structure (AWS Bedrock)

### Claude 3 Sonnet Pricing:
- **Input tokens**: $0.003 per 1,000 tokens (~750 words)
- **Output tokens**: $0.015 per 1,000 tokens (~750 words)

### Typical Costs Per Paper:
- Small paper (10-20 pages): **$0.10 - $0.20**
- Medium paper (20-40 pages): **$0.20 - $0.40**
- Large paper (40+ pages): **$0.40 - $0.80**

### Example: 3 Papers Analysis
- Total cost: **~$0.60 - $1.50**
- Not free, but very affordable

---

## 🆓 FREE Alternatives (No Charges)

### Option 1: AWS Free Tier (Limited Free Usage)

**AWS Bedrock Free Tier:**
- **Not available** - AWS Bedrock does NOT have a free tier
- You pay for every API call from day one

**AWS Credits:**
- New AWS accounts get **$300 in credits** (valid for 12 months)
- Can be used for Bedrock
- Enough for ~200-600 paper analyses

**How to Get:**
1. Create new AWS account
2. Receive $300 in credits automatically
3. Use credits for Bedrock API calls
4. Monitor usage in AWS Cost Explorer

---

### Option 2: Use Free Local LLMs (Completely Free)

**Best Free Options:**

#### A. Ollama (Recommended - Easiest)
- **Cost**: FREE
- **Models**: Llama 3, Mistral, Phi-3, etc.
- **Runs**: Locally on your computer
- **Quality**: Good (not as good as Claude, but free)

**Setup:**
```bash
# 1. Install Ollama
# Download from: https://ollama.ai

# 2. Pull a model
ollama pull llama3:8b

# 3. Test it
ollama run llama3:8b
```

#### B. LM Studio
- **Cost**: FREE
- **Models**: Many open-source models
- **Runs**: Locally with GUI
- **Quality**: Good

**Setup:**
1. Download from: https://lmstudio.ai
2. Install and open
3. Download a model (Llama 3, Mistral, etc.)
4. Start local server

#### C. GPT4All
- **Cost**: FREE
- **Models**: Multiple free models
- **Runs**: Locally with simple interface
- **Quality**: Decent

**Setup:**
1. Download from: https://gpt4all.io
2. Install and run
3. Download models
4. Use via GUI or API

---

### Option 3: Free API Services (Limited Free Tier)

#### A. Hugging Face Inference API
- **Cost**: FREE tier available
- **Models**: Many open-source models
- **Limits**: Rate limited on free tier
- **Quality**: Varies by model

**Setup:**
```bash
# 1. Sign up at huggingface.co
# 2. Get API token
# 3. Use Inference API
```

#### B. Groq (Fast & Free)
- **Cost**: FREE tier with generous limits
- **Models**: Llama 3, Mixtral, Gemma
- **Speed**: Very fast
- **Quality**: Good

**Setup:**
1. Sign up at: https://groq.com
2. Get API key (free)
3. Use their API

#### C. Together AI
- **Cost**: $25 free credits for new users
- **Models**: Many open-source models
- **Quality**: Good

---

## 🔧 How to Modify Research LLM for Free Alternatives

### Option 1: Use Ollama (Local & Free)

**Step 1: Install Ollama**
```bash
# Download and install from https://ollama.ai
ollama pull llama3:8b
```

**Step 2: Create Ollama Client**

Create `Research LLM/src/generators/ollama_client.py`:

```python
"""Ollama client for local LLM inference."""
import requests
import json


class OllamaClient:
    """Wrapper for Ollama API."""
    
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3:8b"):
        self.base_url = base_url
        self.model = model
    
    def invoke_model(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
        """Invoke Ollama model."""
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        result = response.json()
        return result.get("response", "")
```

**Step 3: Modify Research Analyzer**

In `Research LLM/src/generators/research_analyzer.py`:

```python
# Change import
from .ollama_client import OllamaClient

# Change initialization
def __init__(self, client=None):
    self.client = client or OllamaClient()
```

**Step 4: Run**
```bash
# Start Ollama (if not running)
ollama serve

# Run your app
python run.py
```

---

### Option 2: Use Groq (Free API)

**Step 1: Get Groq API Key**
1. Sign up at https://groq.com
2. Get free API key
3. No credit card required

**Step 2: Create Groq Client**

Create `Research LLM/src/generators/groq_client.py`:

```python
"""Groq client for fast inference."""
import os
from groq import Groq


class GroqClient:
    """Wrapper for Groq API."""
    
    def __init__(self, api_key: str = None, model: str = "llama3-70b-8192"):
        self.api_key = api_key or os.environ.get("GROQ_API_KEY")
        self.model = model
        self.client = Groq(api_key=self.api_key)
    
    def invoke_model(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
        """Invoke Groq model."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        return response.choices[0].message.content
```

**Step 3: Install Groq SDK**
```bash
pip install groq
```

**Step 4: Set API Key**
```bash
# Windows
set GROQ_API_KEY=your_api_key_here

# Linux/Mac
export GROQ_API_KEY=your_api_key_here
```

**Step 5: Modify Research Analyzer**
```python
from .groq_client import GroqClient

def __init__(self, client=None):
    self.client = client or GroqClient()
```

---

### Option 3: Use Hugging Face (Free)

**Step 1: Get HF Token**
1. Sign up at https://huggingface.co
2. Get access token (free)
3. No credit card required

**Step 2: Create HF Client**

Create `Research LLM/src/generators/huggingface_client.py`:

```python
"""Hugging Face Inference API client."""
import os
import requests


class HuggingFaceClient:
    """Wrapper for Hugging Face Inference API."""
    
    def __init__(self, api_key: str = None, model: str = "meta-llama/Llama-3-8b-chat-hf"):
        self.api_key = api_key or os.environ.get("HF_TOKEN")
        self.model = model
        self.api_url = f"https://api-inference.huggingface.co/models/{model}"
    
    def invoke_model(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
        """Invoke HF model."""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": max_tokens,
                "temperature": temperature
            }
        }
        
        response = requests.post(self.api_url, headers=headers, json=payload)
        response.raise_for_status()
        
        result = response.json()
        return result[0].get("generated_text", "")
```

**Step 3: Set Token**
```bash
set HF_TOKEN=your_token_here
```

---

## 📊 Comparison of Free Alternatives

| Option | Cost | Quality | Speed | Setup | Internet |
|--------|------|---------|-------|-------|----------|
| **AWS Credits** | Free ($300) | Excellent | Fast | Easy | Required |
| **Ollama** | Free | Good | Medium | Easy | Not Required |
| **Groq** | Free | Good | Very Fast | Easy | Required |
| **Hugging Face** | Free | Varies | Slow | Easy | Required |
| **LM Studio** | Free | Good | Medium | Easy | Not Required |
| **GPT4All** | Free | Decent | Slow | Easy | Not Required |

---

## 🎯 Recommended Free Setup

### For Best Quality (with internet):
1. **Use AWS Free Credits** ($300 for new accounts)
2. **Then switch to Groq** (free tier)

### For Offline/Privacy:
1. **Use Ollama** with Llama 3
2. **Or LM Studio** with Mistral

### For No Setup:
1. **Use Groq** (just API key)
2. **Or Hugging Face** (just token)

---

## 🚀 Quick Start: Ollama (Completely Free)

### 1. Install Ollama
```bash
# Download from https://ollama.ai
# Install and run
```

### 2. Pull Model
```bash
ollama pull llama3:8b
```

### 3. Modify Code
```python
# In research_analyzer.py
from .ollama_client import OllamaClient

def __init__(self):
    self.client = OllamaClient()
```

### 4. Run
```bash
python run.py
```

**That's it! Completely free, no API keys, no charges!**

---

## 💡 Cost Comparison

### 100 Papers Analysis:

| Option | Cost |
|--------|------|
| AWS Bedrock (Claude) | $20-40 |
| AWS Free Credits | $0 (until credits run out) |
| Ollama (Local) | $0 (forever) |
| Groq (Free tier) | $0 (with limits) |
| Hugging Face | $0 (with limits) |

---

## ⚠️ Trade-offs

### AWS Bedrock (Claude):
- ✅ Best quality
- ✅ Most accurate
- ✅ Best structured output
- ❌ Costs money

### Free Alternatives:
- ✅ No cost
- ✅ Unlimited usage (local)
- ✅ Privacy (local)
- ❌ Lower quality
- ❌ Less accurate
- ❌ May need more prompting

---

## 🎓 Summary

### To Run Without Paying:

**Option 1: AWS Free Credits**
- Get $300 free credits with new AWS account
- Use for ~200-600 paper analyses
- Best quality, no cost initially

**Option 2: Ollama (Best for Offline)**
- Install Ollama
- Download Llama 3
- Modify code to use OllamaClient
- Completely free forever

**Option 3: Groq (Best for Online)**
- Sign up for free
- Get API key
- Modify code to use GroqClient
- Free tier with generous limits

**Option 4: Hugging Face**
- Sign up for free
- Get token
- Use Inference API
- Free with rate limits

---

## 📝 Implementation Files Needed

To switch to free alternatives, you need:

1. **New client file**: `ollama_client.py` or `groq_client.py`
2. **Modify**: `research_analyzer.py` (change client initialization)
3. **Update**: `requirements.txt` (add new dependencies if needed)

I can help you implement any of these options if you'd like!

---

**Recommendation**: Start with **AWS Free Credits** ($300) for best quality, then switch to **Ollama** (local, free forever) or **Groq** (online, free tier) when credits run out.
