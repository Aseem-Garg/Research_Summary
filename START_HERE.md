# 🎯 START HERE - Research LLM Setup

Welcome! This guide will get you analyzing research papers in **5 minutes**.

## What This Tool Does

📄 Upload multiple research papers (PDFs)  
🤖 AI analyzes each paper automatically  
📊 Get comparative analysis across all papers  
📝 Download Word document + PowerPoint presentation  

## Choose Your Setup

### 🚀 Option 1: Groq (RECOMMENDED)
**Best for: Speed and convenience**

- ⚡ **10x faster** than local models
- ⏱️ **5-minute setup**
- 💾 **No downloads** (no model files)
- 🆓 **14,400 free requests/day**

**→ [Start with Groq](QUICK_START_GROQ.md)** ← Click here!

---

### 🔒 Option 2: Ollama
**Best for: Privacy and offline use**

- 🔐 **100% private** (runs locally)
- 📡 **Works offline**
- ♾️ **Unlimited** (no rate limits)
- ⏱️ 30+ minute setup
- 💾 1-7 GB download

**→ [Setup Ollama](INSTALL_OLLAMA.md)**

---

### 🤔 Not Sure?
**→ [Compare Options](CHOOSE_YOUR_LLM.md)**

## Quick Start with Groq (5 Minutes)

### Step 1: Get API Key (2 min)
1. Visit: https://console.groq.com/
2. Sign up (free, no credit card)
3. Create API key
4. Copy it

### Step 2: Install (1 min)
```bash
pip install groq
```

### Step 3: Configure (1 min)
```cmd
set GROQ_API_KEY=your_key_here
set LLM_PROVIDER=groq
```

### Step 4: Run (1 min)
```bash
python run.py
```

### Step 5: Use It!
1. Open: http://127.0.0.1:5001
2. Upload PDFs
3. Click "Analyze"
4. Download reports!

## Test Your Setup

```bash
python test_groq.py
```

Should show:
```
✅ API Key found
✅ Groq SDK installed
✅ API Connection Successful!
🎉 Groq is ready to use!
```

## What You Get

### Word Document Report
- Executive summary
- Common themes across papers
- Comparative analysis
- Individual paper summaries
- Research gaps identified
- Future directions

### PowerPoint Presentation
- Title slide
- Key findings
- Methodologies comparison
- Areas of consensus
- Contradictions
- Research gaps
- Individual paper highlights

## Example Workflow

1. **Upload** 3-5 research papers
2. **Wait** 2-3 minutes (with Groq)
3. **Download** Word + PowerPoint
4. **Use** for literature review, grant writing, etc.

## Need Help?

### Documentation
- 📖 [Groq Quick Start](QUICK_START_GROQ.md) - 5-minute setup
- 📖 [Groq Setup Guide](GROQ_SETUP.md) - Detailed guide
- 📖 [Ollama Setup](INSTALL_OLLAMA.md) - Local setup
- 📖 [Choose Your LLM](CHOOSE_YOUR_LLM.md) - Comparison
- 📖 [Main README](README.md) - Full documentation

### Test Scripts
- `python test_groq.py` - Test Groq connection
- `run_with_groq.bat` - Windows batch file

### Troubleshooting

**"GROQ_API_KEY not set"**
```cmd
set GROQ_API_KEY=your_key_here
```

**"Module 'groq' not found"**
```cmd
pip install groq
```

**"Rate limit exceeded"**
- You've used 14,400 requests today
- Wait 24 hours or switch to Ollama

## System Requirements

- Python 3.8+
- Internet connection (for Groq)
- 4GB RAM minimum
- Modern web browser

## Supported Files

- ✅ PDF files only
- ✅ Multiple files at once
- ✅ Up to 100MB total
- ✅ Any language (English works best)

## Privacy & Security

### Groq
- Data sent to Groq servers
- Processed in cloud
- Not stored permanently
- Subject to Groq privacy policy

### Ollama
- 100% local processing
- No data leaves your computer
- Complete privacy
- Works offline

## Next Steps

1. ✅ Choose your setup (Groq recommended)
2. ✅ Follow the quick start guide
3. ✅ Test with `test_groq.py`
4. ✅ Upload your first papers!

---

## 🚀 Ready to Start?

**→ [Groq Quick Start (5 min)](QUICK_START_GROQ.md)** ← Recommended!

**→ [Ollama Setup (30 min)](INSTALL_OLLAMA.md)** ← For privacy

---

**Questions? Check the [Main README](README.md) for full documentation.**
