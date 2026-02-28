"""Test script to process papers from test_papers folder using Groq."""
import os
import sys
from pathlib import Path

# Set LLM provider (API key will be read from src/Groq_API file)
os.environ['LLM_PROVIDER'] = 'groq'

from src.processors import PDFProcessor
from src.generators import ResearchAnalyzer
from src.generators.groq_client import GroqClient
from src.generators.report_generator import ReportGenerator

def main():
    print("=" * 60)
    print("  Research LLM - Groq API Test")
    print("=" * 60)
    print()
    
    print(f"✅ LLM Provider: {os.environ.get('LLM_PROVIDER')}")
    print(f"✅ API Key will be loaded from src/Groq_API file")
    print()
    
    # Setup paths
    test_papers_dir = Path("test_papers")
    test_output_dir = Path("test_output")
    test_output_dir.mkdir(exist_ok=True)
    
    # Get PDF files
    pdf_files = list(test_papers_dir.glob("*.pdf"))
    
    if not pdf_files:
        print("❌ No PDF files found in test_papers folder!")
        return
    
    print(f"Found {len(pdf_files)} PDF files:")
    for pdf in pdf_files:
        print(f"  - {pdf.name}")
    print()
    
    # Stage 1: Extract PDFs
    print("Stage 1: Extracting PDFs...")
    print("-" * 60)
    pdf_processor = PDFProcessor()
    papers_data = []
    
    for i, pdf_path in enumerate(pdf_files, 1):
        print(f"[{i}/{len(pdf_files)}] Extracting: {pdf_path.name}")
        paper_data = pdf_processor.process(str(pdf_path), pdf_path.name)
        papers_data.append(paper_data)
        print(f"    ✅ Extracted {paper_data['metadata'].total_pages} pages")
    
    print()
    print(f"✅ Extracted {len(papers_data)} papers")
    print()
    
    # Stage 2: Analyze with Groq
    print("Stage 2: Analyzing papers with Groq API...")
    print("-" * 60)
    
    try:
        # Initialize Groq client
        print("Initializing Groq client...")
        client = GroqClient()
        print("✅ Groq client initialized")
        print()
        
        analyzer = ResearchAnalyzer(client=client)
        paper_summaries = []
        
        for i, (paper_data, pdf_path) in enumerate(zip(papers_data, pdf_files), 1):
            print(f"[{i}/{len(papers_data)}] Analyzing: {pdf_path.name}")
            print(f"    Model: llama-3.3-70b-versatile")
            print(f"    Processing...")
            
            summary = analyzer.analyze_paper(paper_data, pdf_path.name)
            paper_summaries.append(summary)
            
            print(f"    ✅ Analysis complete")
            print(f"    Title: {summary.metadata.title[:60]}...")
            print(f"    Key Findings: {len(summary.key_findings)}")
            print()
        
        print(f"✅ Analyzed {len(paper_summaries)} papers")
        print()
        
    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Stage 3: Comparative Analysis
    print("Stage 3: Performing comparative analysis...")
    print("-" * 60)
    
    try:
        comparative_analysis = analyzer.comparative_analysis(paper_summaries)
        print("✅ Comparative analysis complete")
        print(f"    Common themes: {len(comparative_analysis.common_themes)}")
        print(f"    Research gaps: {len(comparative_analysis.research_gaps)}")
        print()
        
    except Exception as e:
        print(f"❌ Error during comparative analysis: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Stage 4: Generate Reports
    print("Stage 4: Generating report...")
    print("-" * 60)
    
    try:
        report_gen = ReportGenerator()
        
        # Generate Word document
        print("Generating Word document...")
        docx_bytes = report_gen.generate_docx_report(comparative_analysis)
        docx_path = test_output_dir / "research_analysis_report.docx"
        with open(docx_path, 'wb') as f:
            f.write(docx_bytes)
        print(f"✅ Word document saved: {docx_path}")
        print(f"    Size: {len(docx_bytes):,} bytes")
        print()
        
    except Exception as e:
        print(f"❌ Error generating report: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Summary
    print("=" * 60)
    print("  🎉 Processing Complete!")
    print("=" * 60)
    print()
    print(f"Papers analyzed: {len(pdf_files)}")
    print(f"Output directory: {test_output_dir.absolute()}")
    print()
    print("Generated file:")
    print(f"  - {docx_path.name}")
    print()
    print("✅ All done! Check the test_output folder for results.")
    print()

if __name__ == "__main__":
    main()
