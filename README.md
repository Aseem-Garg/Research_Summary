# Research LLM - Multi-Paper Analysis Tool

> **🎯 NEW USER? [START HERE](START_HERE.md) for 5-minute setup!**

An AI-powered application for analyzing and comparing multiple research papers simultaneously. Upload multiple PDF research papers and get a comprehensive comparative analysis report.

## 🚀 NEW: Now with Groq API Support!

Choose your preferred LLM provider:

### Option 1: Groq API (Recommended) ⚡
- ✅ **10x FASTER** - 300+ tokens/second
- ✅ **14,400 free requests/day**
- ✅ **No downloads** - No model files
- ✅ **5-minute setup** - Just get an API key
- ✅ **No credit card** required
- 📖 **[Quick Start Guide](QUICK_START_GROQ.md)**

### Option 2: Ollama (Local) 🔒
- ✅ **100% FREE** - No API costs
- ✅ **Privacy** - Runs locally
- ✅ **Offline** - No internet needed
- ✅ **Unlimited** - No rate limits
- ⚠️ Requires 1-7GB download
- 📖 **[Ollama Setup Guide](INSTALL_OLLAMA.md)**

## Features

- 📄 **Multi-Paper Upload**: Upload multiple PDF research papers at once
- 🤖 **AI-Powered Analysis**: Uses Llama 3 via Ollama for intelligent analysis
- 📊 **Comprehensive Summaries**: Extracts key findings, methodology, results, and conclusions
- 🔍 **Comparative Analysis**: Identifies common themes, contradictions, and research gaps
- 📝 **Dual Output**: Generates both Word document and PowerPoint presentation
- ⚡ **Real-time Progress**: Live progress updates during analysis
- 🎨 **Modern UI**: Clean, intuitive drag-and-drop interface
- 💰 **100% Free**: No API costs, runs completely locally

## What It Extracts

### For Each Paper:
- Title, authors, publication year, journal, DOI
- Abstract and keywords
- Research gap addressed
- Methodology used
- Key findings and results
- Conclusions
- Limitations
- Future work suggestions

### Comparative Analysis:
- Common themes across papers
- Methodologies comparison
- Synthesized key findings
- Research gaps identified
- Contradictions and divergences
- Areas of consensus
- Future research directions

## Requirements

- Python 3.8+
- Ollama installed and running
- 8GB RAM minimum (16GB recommended)

## Installation

### Quick Start with Groq (5 minutes) ⚡

**Best for: Fast processing, no downloads**

1. Get free API key: https://console.groq.com/
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set environment variables:
   ```cmd
   set GROQ_API_KEY=your_key_here
   set LLM_PROVIDER=groq
   ```
4. Run:
   ```bash
   python run.py
   ```

📖 **[Full Groq Setup Guide](QUICK_START_GROQ.md)**

---

### Alternative: Ollama (Local)

**Best for: Privacy, offline use**

### Step 1: Install Ollama

**Windows:**
```bash
# Download from: https://ollama.ai/download/windows
# Run the installer
```

**macOS:**
```bash
# Download from: https://ollama.ai/download/mac
# Or use Homebrew:
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Pull the Model

```bash
# Pull Llama 3 (recommended)
ollama pull llama3:8b

# This downloads ~4.7GB
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Start Ollama Server

```bash
# Start Ollama (if not already running)
ollama serve
```

## Usage

### Run the Application

```bash
python run.py
```

The application will start on http://128.0.0.1:5001

### Custom Port

```bash
python run.py --port 8080
```

### Debug Mode

```bash
python run.py --debug
```

### Using the Application

1. Open your browser to http://128.0.0.1:5001
2. Drag and drop PDF files or click to browse
3. Add multiple research papers (PDF only)
4. Click "Analyze Papers"
5. Wait for AI analysis to complete
6. Download the comprehensive Word report

## Project Structure

```
Research LLM/
├── src/
│   ├── app.py                      # Flask application
│   ├── models/
│   │   └── data_models.py          # Data structures
│   ├── processors/
│   │   └── pdf_processor.py        # PDF extraction
│   └── generators/
│       ├── bedrock_client.py       # AWS Bedrock client
│       ├── research_analyzer.py    # AI analysis logic
│       └── report_generator.py     # Word report generation
├── templates/
│   └── index.html                  # Web interface
├── static/
│   └── app.js                      # Frontend logic
├── requirements.txt                # Python dependencies
├── run.py                          # Application entry point
└── README.md                       # This file
```

## Configuration

### Environment Variables

- `PORT`: Server port (default: 5001)
- `DEBUG`: Enable debug mode (default: false)
- `OLLAMA_HOST`: Ollama server URL (default: http://localhost:11434)

### LLM Model

The application uses **Llama 3 (8B)** via Ollama:
- Model: `llama3:8b`
- Size: 4.7GB
- RAM: 8GB minimum
- Quality: Very good (80-90% of Claude quality)
- Cost: FREE

To change the model, edit `src/generators/ollama_client.py`:

```python
def __init__(self, base_url: str = "http://localhost:11434", model: str = "mistral:7b"):
    # Change model name here
```

Available models:
- `llama3:8b` - Recommended (4.7GB)
- `mistral:7b` - Alternative (4.1GB)
- `phi3:mini` - Faster, smaller (2.3GB)
- `gemma:7b` - Google's model (5.0GB)

## Limitations

- **PDF Only**: Only PDF files are supported
- **File Size**: Maximum 100MB total upload size
- **AWS Bedrock**: Requires AWS account with Bedrock access
- **Processing Time**: Analysis time depends on number and size of papers
- **Token Limits**: Very large papers are automatically chunked

## Troubleshooting

### Ollama Connection Error

If you see "Could not connect to Ollama":
1. Make sure Ollama is installed
2. Start Ollama: `ollama serve`
3. Check if running: `curl http://localhost:11434/api/tags`

### Model Not Found

If you see "Model not found":
```bash
# Pull the model
ollama pull llama3:8b

# Check installed models
ollama list
```

### Port Already in Use

```bash
python run.py --port 5002
```

### Import Errors

Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Slow Performance

- Use smaller model: `ollama pull phi3:mini`
- Close other applications
- Increase RAM allocation

## Example Use Cases

- **Literature Review**: Quickly analyze multiple papers for a research project
- **Research Synthesis**: Identify common themes and gaps across studies
- **Methodology Comparison**: Compare research approaches across papers
- **Grant Writing**: Understand the current state of research in your field
- **Academic Writing**: Find contradictions and consensus in literature

## Output Report

The generated Word document includes:

1. **Executive Summary**
   - Total papers analyzed
   - Common themes
   - Key findings synthesis

2. **Comparative Analysis**
   - Methodologies comparison
   - Areas of consensus
   - Contradictions and divergences
   - Research gaps
   - Future directions

3. **Individual Paper Summaries**
   - Full metadata
   - Abstract
   - Keywords
   - Research gap
   - Methodology
   - Key findings
   - Results
   - Conclusions
   - Limitations
   - Future work

## Technology Stack

- **Backend**: Flask (Python)
- **PDF Processing**: PyMuPDF
- **AI/LLM**: Ollama (Llama 3)
- **Report Generation**: python-docx, python-pptx
- **Frontend**: Vanilla JavaScript with SSE
- **Styling**: Custom CSS

## Cost

**100% FREE!**
- No API costs
- No subscription fees
- No usage limits
- Runs completely locally

## License

This project is provided as-is for research and educational purposes.

## Support

For issues or questions, please check:
1. AWS Bedrock is enabled in your account
2. AWS credentials are properly configured
3. All dependencies are installed
4. Python version is 3.8 or higher

## Future Enhancements

- [ ] Support for DOCX input files
- [ ] Citation network analysis
- [ ] Export to multiple formats (PDF, Markdown)
- [ ] Save analysis history
- [ ] Custom analysis templates
- [ ] Batch processing API
- [ ] Integration with reference managers
