# Research LLM - Batch Processing Guide

## 📁 Folder Structure

```
Research LLM/
├── Papers/              ← Input folder (your PDF files)
│   ├── paper1.pdf
│   ├── paper2.pdf
│   └── paper3.pdf
│
├── Output/              ← Output folder (generated reports)
│   ├── research_analysis_report.docx
│   └── research_analysis_presentation.pptx
│
└── test_batch_processing.py  ← Batch processing script
```

## 🚀 How to Use

### Method 1: Using the Test Script (Automated)

1. **Place PDFs in Papers folder**
   ```
   Papers/
   ├── 55Casaglietal.2023-NatureReviewsEarthandEnvironment.pdf
   ├── Hybrid_ML_Approaches.pdf
   └── Korea_ALL.pdf
   ```

2. **Run the batch processing script**
   ```bash
   cd "Research LLM"
   python test_batch_processing.py
   ```

3. **Wait for processing** (1-3 minutes per paper)
   - PDF extraction: ~1 second per file
   - AI analysis: ~60 seconds per paper
   - Comparative analysis: ~30 seconds
   - Report generation: ~4 seconds

4. **Find outputs in Output folder**
   ```
   Output/
   ├── research_analysis_report.docx
   └── research_analysis_presentation.pptx
   ```

### Method 2: Using the Web Interface

1. **Start the server**
   ```bash
   cd "Research LLM"
   python run.py
   ```

2. **Open browser**
   ```
   http://128.0.0.1:5001
   ```

3. **Upload PDFs from Papers folder**
   - Drag and drop files
   - Or click to browse

4. **Download results**
   - Click "📄 Download Word Report"
   - Click "📊 Download PowerPoint"

5. **Save to Output folder manually**

## 📊 Test Script Output

### Console Output Example:

```
============================================================
  Research LLM - Batch Processing Test
============================================================

📁 Input Folder: C:\...\Research LLM\Papers
📁 Output Folder: C:\...\Research LLM\Output
📄 Found 3 PDF files

  1. 55Casaglietal.2023-NatureReviewsEarthandEnvironment.pdf
  2. Hybrid_ML_Approaches.pdf
  3. Korea_ALL.pdf

============================================================

Stage 1: Extracting PDFs...
------------------------------------------------------------
  [1/3] Extracting 55Casaglietal.2023-NatureReviewsEarthandEnvironment.pdf...
      ✅ Extracted 15 pages
  [2/3] Extracting Hybrid_ML_Approaches.pdf...
      ✅ Extracted 23 pages
  [3/3] Extracting Korea_ALL.pdf...
      ✅ Extracted 38 pages

✅ Extraction complete: 3 papers

Stage 2: Analyzing papers with AI...
------------------------------------------------------------
  [1/3] Analyzing 55Casaglietal.2023-NatureReviewsEarthandEnvironment.pdf...
      ✅ Analysis complete
         Title: Machine learning for landslide susceptibility mapping...
         Findings: 5
  [2/3] Analyzing Hybrid_ML_Approaches.pdf...
      ✅ Analysis complete
         Title: Hybrid Machine Learning Approaches for Climate Prediction
         Findings: 6
  [3/3] Analyzing Korea_ALL.pdf...
      ✅ Analysis complete
         Title: Climate Change Impacts in Korea
         Findings: 7

✅ Analysis complete: 3 papers

Stage 3: Performing comparative analysis...
------------------------------------------------------------
  ✅ Comparative analysis complete
     Common themes: 4
     Research gaps: 3
     Consensus areas: 5

Stage 4: Generating reports...
------------------------------------------------------------
  [1/2] Generating Word document...
      ✅ Word document saved: research_analysis_report.docx (245,678 bytes)
  [2/2] Generating PowerPoint presentation...
      ✅ PowerPoint saved: research_analysis_presentation.pptx (125,432 bytes)

============================================================
  ✅ Processing Complete!
============================================================

📊 Summary:
  - Papers processed: 3
  - Total pages: 76
  - Processing time: 215.3 seconds

📁 Output files saved to: C:\...\Research LLM\Output
  - research_analysis_report.docx
  - research_analysis_presentation.pptx

============================================================
```

## 🔧 Script Features

### What the Script Does:

1. **Validates Folders**
   - Checks if Papers folder exists
   - Checks if Output folder exists
   - Lists all PDF files found

2. **Extracts PDFs**
   - Processes each PDF file
   - Extracts text from all pages
   - Shows page count for each file

3. **Analyzes with AI**
   - Sends each paper to Claude 3 Sonnet
   - Extracts metadata, findings, methodology
   - Shows progress for each paper

4. **Comparative Analysis**
   - Compares all papers
   - Identifies themes, gaps, contradictions
   - Synthesizes findings

5. **Generates Reports**
   - Creates Word document (DOCX)
   - Creates PowerPoint presentation (PPTX)
   - Saves both to Output folder

6. **Shows Summary**
   - Total papers processed
   - Total pages analyzed
   - Processing time
   - Output file locations

## ⚙️ Configuration

### Modify the Script:

```python
# Change input/output folders
papers_dir = Path("Papers")      # Change to your input folder
output_dir = Path("Output")      # Change to your output folder

# Change output filenames
docx_path = output_dir / "research_analysis_report.docx"
ppt_path = output_dir / "research_analysis_presentation.pptx"
```

## 🎯 Use Cases

### Research Teams:
- Process multiple papers at once
- Generate reports automatically
- Save time on literature reviews

### Academic Writing:
- Analyze papers for your research
- Get structured summaries
- Identify research gaps

### Grant Applications:
- Review related work quickly
- Find consensus and contradictions
- Support your proposal

## 📝 Requirements

### Prerequisites:
- Python 3.8+
- AWS account with Bedrock access
- AWS CLI configured
- All dependencies installed

### Install Dependencies:
```bash
pip install -r requirements.txt
```

### Configure AWS:
```bash
aws configure
```

## ⚠️ Important Notes

### Processing Time:
- **Small papers** (10-20 pages): ~1-2 minutes each
- **Medium papers** (20-40 pages): ~2-3 minutes each
- **Large papers** (40+ pages): ~3-5 minutes each

### AWS Costs:
- Claude 3 Sonnet pricing applies
- Approximately $0.003 per 1K input tokens
- Approximately $0.015 per 1K output tokens
- Typical paper: ~$0.10-0.30 per analysis

### File Limits:
- Maximum 100MB total upload size
- PDF format only
- No limit on number of papers (but processing time increases)

## 🐛 Troubleshooting

### Error: Papers folder not found
```bash
# Create the folder
mkdir Papers
```

### Error: Output folder not found
```bash
# Create the folder
mkdir Output
```

### Error: AWS credentials not configured
```bash
# Configure AWS
aws configure
```

### Error: Module not found
```bash
# Install dependencies
pip install -r requirements.txt
```

### Error: Bedrock API error
- Check AWS credentials
- Verify Bedrock access in your region
- Ensure Claude 3 Sonnet is available

## 📊 Expected Output

### Word Document:
- **File**: research_analysis_report.docx
- **Size**: 100-500 KB
- **Pages**: 20-50 pages
- **Content**: Complete analysis with all details

### PowerPoint:
- **File**: research_analysis_presentation.pptx
- **Size**: 50-200 KB
- **Slides**: 10-20 slides
- **Content**: Visual summary with key highlights

## ✅ Success Indicators

### Script Completed Successfully:
- ✅ All PDFs extracted
- ✅ All papers analyzed
- ✅ Comparative analysis done
- ✅ Both reports generated
- ✅ Files saved to Output folder
- ✅ No error messages

### Check Output Files:
```bash
# List output files
ls Output/

# Check file sizes
ls -lh Output/
```

## 🎓 Summary

The batch processing script provides:
1. **Automated Processing**: No manual intervention needed
2. **Progress Tracking**: See what's happening at each stage
3. **Error Handling**: Clear error messages if something fails
4. **Dual Outputs**: Both Word and PowerPoint generated
5. **Time Tracking**: Know how long processing took

Perfect for processing multiple research papers efficiently!

---

**Script Location**: `Research LLM/test_batch_processing.py`
**Input Folder**: `Research LLM/Papers/`
**Output Folder**: `Research LLM/Output/`
