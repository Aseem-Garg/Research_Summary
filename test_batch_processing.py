"""Batch processing script for testing Research LLM with Papers folder."""
import os
import sys
from datetime import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.processors import PDFProcessor
from src.generators import ResearchAnalyzer
from src.generators.report_generator import ReportGenerator


def process_papers_folder():
    """Process all PDFs in Papers folder and save outputs to Output folder."""
    
    # Setup paths
    papers_dir = Path("test_papers")
    output_dir = Path("test_output")
    
    # Check if Papers folder exists
    if not papers_dir.exists():
        print(f"❌ Error: Papers folder not found at {papers_dir.absolute()}")
        return
    
    # Check if Output folder exists
    if not output_dir.exists():
        print(f"❌ Error: Output folder not found at {output_dir.absolute()}")
        return
    
    # Get all PDF files
    pdf_files = list(papers_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in {papers_dir}")
        return
    
    print(f"\n{'='*60}")
    print(f"  Research LLM - Batch Processing Test")
    print(f"{'='*60}\n")
    print(f"📁 Input Folder: {papers_dir.absolute()}")
    print(f"📁 Output Folder: {output_dir.absolute()}")
    print(f"📄 Found {len(pdf_files)} PDF files\n")
    
    for i, pdf_file in enumerate(pdf_files, 1):
        print(f"  {i}. {pdf_file.name}")
    
    print(f"\n{'='*60}\n")
    
    started_at = datetime.now()
    
    # Stage 1: Extract PDFs
    print("Stage 1: Extracting PDFs...")
    print("-" * 60)
    
    pdf_processor = PDFProcessor()
    papers_data = []
    
    for i, pdf_file in enumerate(pdf_files, 1):
        print(f"  [{i}/{len(pdf_files)}] Extracting {pdf_file.name}...")
        try:
            paper_data = pdf_processor.process(str(pdf_file), pdf_file.name)
            papers_data.append(paper_data)
            print(f"      ✅ Extracted {paper_data['total_pages']} pages")
        except Exception as e:
            print(f"      ❌ Error: {e}")
            return
    
    print(f"\n✅ Extraction complete: {len(papers_data)} papers\n")
    
    # Stage 2: Analyze papers
    print("Stage 2: Analyzing papers with AI...")
    print("-" * 60)
    
    analyzer = ResearchAnalyzer()
    paper_summaries = []
    
    for i, (paper_data, pdf_file) in enumerate(zip(papers_data, pdf_files), 1):
        print(f"  [{i}/{len(papers_data)}] Analyzing {pdf_file.name}...")
        try:
            summary = analyzer.analyze_paper(paper_data, pdf_file.name)
            paper_summaries.append(summary)
            print(f"      ✅ Analysis complete")
            print(f"         Title: {summary.metadata.title[:60]}...")
            print(f"         Findings: {len(summary.key_findings)}")
        except Exception as e:
            print(f"      ❌ Error: {e}")
            import traceback
            traceback.print_exc()
            return
    
    print(f"\n✅ Analysis complete: {len(paper_summaries)} papers\n")
    
    # Stage 3: Comparative analysis
    print("Stage 3: Performing comparative analysis...")
    print("-" * 60)
    
    try:
        comparative_analysis = analyzer.comparative_analysis(paper_summaries)
        print(f"  ✅ Comparative analysis complete")
        print(f"     Common themes: {len(comparative_analysis.common_themes)}")
        print(f"     Research gaps: {len(comparative_analysis.research_gaps)}")
        print(f"     Consensus areas: {len(comparative_analysis.consensus_areas)}")
    except Exception as e:
        print(f"  ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    print()
    
    # Stage 4: Generate reports
    print("Stage 4: Generating reports...")
    print("-" * 60)
    
    report_gen = ReportGenerator()
    
    # Generate Word document
    print("  [1/2] Generating Word document...")
    try:
        docx_bytes = report_gen.generate_docx_report(comparative_analysis)
        docx_path = output_dir / "research_analysis_report.docx"
        with open(docx_path, 'wb') as f:
            f.write(docx_bytes)
        print(f"      ✅ Word document saved: {docx_path.name} ({len(docx_bytes):,} bytes)")
    except Exception as e:
        print(f"      ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Generate PowerPoint
    print("  [2/2] Generating PowerPoint presentation...")
    try:
        ppt_bytes = report_gen.generate_ppt_report(comparative_analysis)
        ppt_path = output_dir / "research_analysis_presentation.pptx"
        with open(ppt_path, 'wb') as f:
            f.write(ppt_bytes)
        print(f"      ✅ PowerPoint saved: {ppt_path.name} ({len(ppt_bytes):,} bytes)")
    except Exception as e:
        print(f"      ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Calculate processing time
    completed_at = datetime.now()
    duration = completed_at - started_at
    processing_time = f"{duration.total_seconds():.1f} seconds"
    
    print(f"\n{'='*60}")
    print(f"  ✅ Processing Complete!")
    print(f"{'='*60}\n")
    print(f"📊 Summary:")
    print(f"  - Papers processed: {len(pdf_files)}")
    print(f"  - Total pages: {sum(p['total_pages'] for p in papers_data)}")
    print(f"  - Processing time: {processing_time}")
    print(f"\n📁 Output files saved to: {output_dir.absolute()}")
    print(f"  - {docx_path.name}")
    print(f"  - {ppt_path.name}")
    print(f"\n{'='*60}\n")


if __name__ == "__main__":
    try:
        process_papers_folder()
    except KeyboardInterrupt:
        print("\n\n❌ Processing interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
