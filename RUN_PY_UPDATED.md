# ✅ run.py Now Includes Groq by Default!

## What Changed

`python run.py` now automatically:
1. ✅ Sets `LLM_PROVIDER=groq` as default
2. ✅ Loads API key from `src/Groq_API` file
3. ✅ Shows LLM provider in startup message
4. ✅ Works exactly like `run_groq.bat`

## Usage

### Simple - Just Run:
```bash
python run.py
```

That's it! No environment variables needed!

### With Options:
```bash
python run.py --port 8080          # Custom port
python run.py --debug              # Debug mode
python run.py --host 0.0.0.0       # Bind to all interfaces
```

## What Happens When You Run

```
Setting LLM Provider to: groq
Loaded Groq API key from file: gsk_zX3ZBN...

============================================================
  Research LLM - Multi-Paper Analysis
============================================================

  Access URL: http://127.0.0.1:5001

  Port: 5001
  Debug Mode: Disabled
  LLM Provider: GROQ

  Press Ctrl+C to stop the server
============================================================
```

## Modified Files

### 1. `run.py`
Added:
- `load_groq_api_key()` function - Loads API key from file
- Automatic `LLM_PROVIDER=groq` setting
- Automatic API key loading
- LLM provider display in startup message

### 2. `src/app.py`
Changed default from `'ollama'` to `'groq'`:
```python
llm_provider = os.environ.get('LLM_PROVIDER', 'groq').lower()
```

## API Key Loading Priority

1. **Environment Variable** - If `GROQ_API_KEY` is already set
2. **File** - Loads from `src/Groq_API` file
3. **Groq Client** - Falls back to client's file loading

## File Locations Checked

The `load_groq_api_key()` function checks:
1. `src/Groq_API` ✅ (Found here!)
2. `Groq_API` (project root)
3. `<script_dir>/src/Groq_API`

## Switch to Ollama

If you want to use Ollama instead:

```bash
set LLM_PROVIDER=ollama
python run.py
```

Or create a `run_ollama.bat`:
```bat
@echo off
set LLM_PROVIDER=ollama
python run.py
```

## Benefits

✅ **No batch files needed** - Just `python run.py`  
✅ **No environment variables** - Loads from file automatically  
✅ **Cross-platform** - Works on Windows, Mac, Linux  
✅ **Simple** - One command to run  
✅ **Flexible** - Still supports env vars and options  

## Comparison

### Before:
```bash
# Option 1: Set env vars
set GROQ_API_KEY=your_key_here
set LLM_PROVIDER=groq
python run.py

# Option 2: Use batch file
python run_groq.bat
```

### After:
```bash
# Just run!
python run.py
```

## Test Results

```
✅ API Key loaded successfully!
✅ Key starts with: gsk_zX3ZBN...
✅ Key length: 56 characters
✅ Groq client initialized successfully!
✅ Current model: llama-3.3-70b-versatile
🎉 Everything works! run.py is ready!
```

## Command Line Options

```bash
python run.py -h              # Show help
python run.py --port 8080     # Custom port
python run.py --debug         # Enable debug mode
python run.py --host 0.0.0.0  # Bind to all interfaces
```

## Examples

### Basic Usage:
```bash
python run.py
```

### Custom Port:
```bash
python run.py --port 8080
```

### Debug Mode:
```bash
python run.py --debug
```

### All Options:
```bash
python run.py --port 8080 --debug --host 0.0.0.0
```

## Summary

Now you can simply run:
```bash
python run.py
```

And it will:
- ✅ Use Groq API by default
- ✅ Load API key from `src/Groq_API` file
- ✅ Start the server on port 5001
- ✅ Show LLM provider in startup message

**No batch files, no environment variables, just run!** 🚀
