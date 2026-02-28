# Quick Start Guide - Research LLM

Get up and running in 3 minutes!

## Prerequisites

✅ Python 3.8 or higher installed
✅ AWS account with Bedrock access
✅ AWS CLI configured

## Step 1: Install Dependencies (1 minute)

```bash
cd "Research LLM"
pip install -r requirements.txt
```

## Step 2: Configure AWS (1 minute)

If not already configured:

```bash
aws configure
```

Enter:
- AWS Access Key ID
- AWS Secret Access Key  
- Default region: `us-east-1`
- Output format: `json`

## Step 3: Run the App (30 seconds)

```bash
python run.py
```

You should see:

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

## Step 4: Use the App (30 seconds)

1. Open browser: http://128.0.0.1:5001
2. Drag & drop PDF research papers
3. Click "Analyze Papers"
4. Wait for analysis
5. Download Word report

## That's It! 🎉

You're now analyzing research papers with AI!

## Quick Tips

- Upload 2-5 papers for best comparative analysis
- Each paper can be up to 50MB
- Total upload limit: 100MB
- Analysis takes 1-3 minutes per paper
- Report includes individual summaries + comparative analysis

## Troubleshooting

**Port already in use?**
```bash
python run.py --port 5002
```

**AWS errors?**
- Check `aws configure` is set up
- Verify Bedrock access in your AWS account
- Ensure region supports Bedrock (us-east-1 recommended)

**Import errors?**
```bash
pip install -r requirements.txt
```

## Example Workflow

1. **Collect Papers**: Download 3-5 research papers as PDFs
2. **Upload**: Drag all PDFs into the app
3. **Analyze**: Click analyze and wait 3-5 minutes
4. **Review**: Download and open the Word report
5. **Insights**: Read comparative analysis section first

## What You Get

📄 **Individual Summaries**
- Key findings
- Methodology
- Results & conclusions
- Limitations

🔍 **Comparative Analysis**
- Common themes
- Research gaps
- Contradictions
- Future directions

📝 **Professional Report**
- Ready for literature review
- Formatted Word document
- Organized by sections

Enjoy analyzing research papers with AI! 🚀
