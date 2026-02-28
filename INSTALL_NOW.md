# Install Ollama Now - Complete Guide

## 🎯 Step-by-Step Installation

### Step 1: Download Ollama (2 minutes)

**Option A: Direct Download**
1. Open this link in your browser:
   ```
   https://ollama.ai/download/windows
   ```
2. Click the "Download for Windows" button
3. Save the file (OllamaSetup.exe)

**Option B: Manual Download**
1. Go to: https://ollama.ai
2. Click "Download"
3. Select "Windows"
4. Download OllamaSetup.exe

### Step 2: Install Ollama (2 minutes)

1. **Run the installer** (OllamaSetup.exe)
2. Click "Next" through the installation wizard
3. Accept the license agreement
4. Choose installation location (default is fine)
5. Click "Install"
6. Wait for installation to complete
7. Click "Finish"

**Ollama will start automatically after installation**

### Step 3: Verify Installation (30 seconds)

Open a **NEW** terminal (PowerShell or Command Prompt) and run:

```bash
ollama --version
```

You should see:
```
ollama version 0.x.x
```

If you see this, Ollama is installed! ✅

### Step 4: Pull the Model (5-10 minutes)

In the same terminal, run:

```bash
ollama pull llama3:8b
```

You'll see:
```
pulling manifest
pulling 6a0746a1ec1a... 100% ▕████████████████▏ 4.7 GB
pulling 4fa551d4f938... 100% ▕████████████████▏  12 KB
pulling 8ab4849b038c... 100% ▕████████████████▏  254 B
pulling 577073ffcc6c... 100% ▕████████████████▏  110 B
pulling ad1518640c43... 100% ▕████████████████▏  483 B
verifying sha256 digest
writing manifest
success
```

**This downloads ~4.7GB - be patient!**

### Step 5: Start Ollama Server (10 seconds)

In the terminal, run:

```bash
ollama serve
```

You'll see:
```
time=2024-XX-XX level=INFO source=server.go:123 msg="Ollama server starting"
time=2024-XX-XX level=INFO source=server.go:456 msg="listening on 127.0.0.1:11434"
```

**Keep this terminal open!** Ollama is now running.

### Step 6: Test Ollama (30 seconds)

Open a **NEW** terminal and run:

```bash
ollama run llama3:8b "Hello, how are you?"
```

You should get a response like:
```
I'm doing well, thank you for asking! How can I help you today?
```

If you see this, Ollama is working! ✅

### Step 7: Run Research LLM (10 seconds)

In the new terminal (not the one running `ollama serve`), run:

```bash
cd "Research LLM"
python run.py
```

You'll see:
```
============================================================
  Research LLM - Multi-Paper Analysis
============================================================

  Access URL: http://128.0.0.1:5001

  Port: 5001
  Debug Mode: Disabled

  Press Ctrl+C to stop the server
============================================================
```

### Step 8: Use the App! (Instant)

1. Open your browser
2. Go to: **http://128.0.0.1:5001**
3. Upload PDF research papers
4. Click "Analyze Papers"
5. Download Word + PowerPoint reports

**You're done! 🎉**

---

## 🐛 Troubleshooting

### "ollama: command not found"

**Solution:**
1. Close all terminals
2. Open a **NEW** terminal
3. Try again

If still not working:
1. Restart your computer
2. Open terminal
3. Try `ollama --version`

### "Cannot connect to Ollama"

**Solution:**
1. Make sure Ollama is running: `ollama serve`
2. Keep that terminal open
3. Use a different terminal for other commands

### Download is slow

**Solution:**
- Be patient, 4.7GB takes time
- Don't close the terminal
- Wait for "success" message

### Installation failed

**Solution:**
1. Run installer as Administrator
2. Disable antivirus temporarily
3. Check you have 5GB free space

---

## 📝 Quick Reference

### Terminal 1 (Keep Open):
```bash
ollama serve
```

### Terminal 2 (For Commands):
```bash
# Check version
ollama --version

# Pull model
ollama pull llama3:8b

# Test model
ollama run llama3:8b "test"

# Run app
cd "Research LLM"
python run.py
```

---

## ⏱️ Time Breakdown

- Download installer: 1 minute
- Install Ollama: 2 minutes
- Pull model: 5-10 minutes (depends on internet)
- Test & run: 1 minute
- **Total: ~10-15 minutes**

---

## 💾 Disk Space

- Ollama: ~500MB
- Llama 3 model: ~4.7GB
- **Total: ~5.2GB**

---

## ✅ Installation Checklist

- [ ] Downloaded OllamaSetup.exe
- [ ] Ran installer
- [ ] Verified: `ollama --version` works
- [ ] Pulled model: `ollama pull llama3:8b`
- [ ] Started server: `ollama serve` (keep running)
- [ ] Tested: `ollama run llama3:8b "test"`
- [ ] Ran app: `python run.py`
- [ ] Opened browser: http://128.0.0.1:5001

---

## 🎓 After Installation

### To Use Research LLM:

**Every time you want to use the app:**

1. **Terminal 1**: `ollama serve` (keep open)
2. **Terminal 2**: `cd "Research LLM" && python run.py`
3. **Browser**: http://128.0.0.1:5001

### To Stop:

1. Press `Ctrl+C` in Terminal 2 (stops app)
2. Press `Ctrl+C` in Terminal 1 (stops Ollama)

---

## 🆘 Need Help?

If you're stuck:
1. Check the terminal for error messages
2. Make sure you have admin rights
3. Try restarting your computer
4. Check antivirus isn't blocking Ollama

---

**Ready? Start with Step 1: Download from https://ollama.ai/download/windows**

Let me know when you've completed each step!
