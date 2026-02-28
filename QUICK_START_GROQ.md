# 🚀 Quick Start with Groq (5 Minutes)

Get your research paper analyzer running in **5 minutes** with Groq's free API!

## Why This is Better

✅ **No model downloads** (saves 1-7 GB)  
✅ **10x faster** processing (300+ tokens/sec)  
✅ **14,400 free requests/day**  
✅ **No credit card** required  
✅ **Works immediately**  

## Step-by-Step Setup

### 1️⃣ Get Your Free API Key (2 minutes)

1. Visit: **https://console.groq.com/**
2. Click **Sign Up** (use your email)
3. Go to **API Keys** → **Create API Key**
4. Copy your key (starts with `gsk_...`)

### 2️⃣ Set Your API Key (1 minute)

Open Command Prompt and run:

```cmd
set GROQ_API_KEY=gsk_your_actual_key_here
set LLM_PROVIDER=groq
```

**💡 Tip:** Replace `gsk_your_actual_key_here` with your actual key!

### 3️⃣ Install Dependencies (1 minute)

```cmd
pip install groq
```

### 4️⃣ Run the Application (1 minute)

```cmd
python run.py
```

Or use the batch file:

```cmd
run_with_groq.bat
```

### 5️⃣ Upload Your Papers

1. Open browser: **http://127.0.0.1:5001**
2. Upload your PDF research papers
3. Click **Analyze Papers**
4. Download Word & PowerPoint reports!

## That's It! 🎉

Your papers will be processed **10x faster** than with local models!

---

## Troubleshooting

### ❌ "GROQ_API_KEY not set"
**Solution:** Run this in Command Prompt:
```cmd
set GROQ_API_KEY=your_key_here
```

### ❌ "Module 'groq' not found"
**Solution:** Install it:
```cmd
pip install groq
```

### ❌ Want to use Ollama instead?
**Solution:** Just don't set `LLM_PROVIDER`:
```cmd
python run.py
```

---

## What You Get

- 📄 **Word Document** - Comprehensive analysis report
- 📊 **PowerPoint** - Presentation-ready slides
- 🔍 **Comparative Analysis** - Themes, gaps, contradictions
- ⚡ **Fast Processing** - 10x faster than local models

---

## Free Tier Limits

- **14,400 requests per day** (plenty for research!)
- **70,000 tokens per minute**
- **No credit card required**
- **No hidden costs**

---

## Need Help?

1. Check **GROQ_SETUP.md** for detailed guide
2. Visit: https://console.groq.com/docs
3. Make sure your API key is set correctly

**Happy researching! 🎓**
