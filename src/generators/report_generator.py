"""Generate comprehensive research reports in DOCX and PPTX formats."""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pptx import Presentation
from pptx.util import Inches as PptInches, Pt as PptPt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor as PptRGBColor
from typing import List
from src.models import ComparativeAnalysis, PaperSummary
import io


class ReportGenerator:
    """Generates Word documents and PowerPoint presentations with research analysis."""
    
    def generate_docx_report(self, analysis: ComparativeAnalysis) -> bytes:
        """Generate a comprehensive research report.
        
        Args:
            analysis: ComparativeAnalysis object
            
        Returns:
            bytes: DOCX file content
        """
        doc = Document()
        
        # Title
        title = doc.add_heading('Research Papers Comparative Analysis', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Summary section
        doc.add_heading('Executive Summary', 1)
        doc.add_paragraph(f'Total Papers Analyzed: {analysis.total_papers}')
        doc.add_paragraph()
        
        # Common Themes
        if analysis.common_themes:
            doc.add_heading('Common Themes', 1)
            for theme in analysis.common_themes:
                doc.add_paragraph(theme, style='List Bullet')
            doc.add_paragraph()
        
        # Key Findings Synthesis
        if analysis.key_findings_synthesis:
            doc.add_heading('Synthesized Key Findings', 1)
            doc.add_paragraph(analysis.key_findings_synthesis)
            doc.add_paragraph()
        
        # Methodologies Comparison
        if analysis.methodologies_comparison:
            doc.add_heading('Methodologies Comparison', 1)
            doc.add_paragraph(analysis.methodologies_comparison)
            doc.add_paragraph()
        
        # Consensus Areas
        if analysis.consensus_areas:
            doc.add_heading('Areas of Consensus', 1)
            for area in analysis.consensus_areas:
                doc.add_paragraph(area, style='List Bullet')
            doc.add_paragraph()
        
        # Contradictions
        if analysis.contradictions:
            doc.add_heading('Contradictions and Divergences', 1)
            for contradiction in analysis.contradictions:
                doc.add_paragraph(contradiction, style='List Bullet')
            doc.add_paragraph()
        
        # Research Gaps
        if analysis.research_gaps:
            doc.add_heading('Identified Research Gaps', 1)
            for gap in analysis.research_gaps:
                doc.add_paragraph(gap, style='List Bullet')
            doc.add_paragraph()
        
        # Future Directions
        if analysis.future_directions:
            doc.add_heading('Future Research Directions', 1)
            for direction in analysis.future_directions:
                doc.add_paragraph(direction, style='List Bullet')
            doc.add_paragraph()
        
        # Individual Paper Summaries
        doc.add_page_break()
        doc.add_heading('Individual Paper Summaries', 1)
        
        for i, paper in enumerate(analysis.paper_summaries, 1):
            # Use paper title as heading instead of "Paper 1, Paper 2"
            doc.add_heading(paper.metadata.title, 2)
            
            # Metadata
            doc.add_paragraph(f"Authors: {', '.join(paper.metadata.authors)}")
            doc.add_paragraph(f"Year: {paper.metadata.publication_year}")
            if paper.metadata.journal != "Not extracted":
                doc.add_paragraph(f"Journal: {paper.metadata.journal}")
            if paper.metadata.doi != "Not extracted":
                doc.add_paragraph(f"DOI: {paper.metadata.doi}")
            doc.add_paragraph()
            
            # Abstract
            if paper.metadata.abstract != "Not extracted":
                doc.add_heading('Abstract', 3)
                doc.add_paragraph(paper.metadata.abstract)
                doc.add_paragraph()
            
            # Keywords
            if paper.metadata.keywords:
                doc.add_heading('Keywords', 3)
                doc.add_paragraph(', '.join(paper.metadata.keywords))
                doc.add_paragraph()
            
            # Research Gap
            if paper.research_gap != "Not extracted":
                doc.add_heading('Research Gap Addressed', 3)
                doc.add_paragraph(paper.research_gap)
                doc.add_paragraph()
            
            # Methodology
            if paper.methodology != "Not extracted":
                doc.add_heading('Methodology', 3)
                doc.add_paragraph(paper.methodology)
                doc.add_paragraph()
            
            # Key Findings
            if paper.key_findings:
                doc.add_heading('Key Findings', 3)
                for finding in paper.key_findings:
                    doc.add_paragraph(finding, style='List Bullet')
                doc.add_paragraph()
            
            # Results
            if paper.results != "Not extracted":
                doc.add_heading('Results', 3)
                doc.add_paragraph(paper.results)
                doc.add_paragraph()
            
            # Conclusions
            if paper.conclusions != "Not extracted":
                doc.add_heading('Conclusions', 3)
                doc.add_paragraph(paper.conclusions)
                doc.add_paragraph()
            
            # Limitations
            if paper.limitations:
                doc.add_heading('Limitations', 3)
                for limitation in paper.limitations:
                    doc.add_paragraph(limitation, style='List Bullet')
                doc.add_paragraph()
            
            # Future Work
            if paper.future_work:
                doc.add_heading('Future Work', 3)
                for work in paper.future_work:
                    doc.add_paragraph(work, style='List Bullet')
                doc.add_paragraph()
            
            if i < len(analysis.paper_summaries):
                doc.add_page_break()
        
        # Save to bytes
        file_stream = io.BytesIO()
        doc.save(file_stream)
        file_stream.seek(0)
        return file_stream.read()

    
    def generate_ppt_report(self, analysis: ComparativeAnalysis) -> bytes:
        """Generate a PowerPoint presentation with research analysis.
        
        Args:
            analysis: ComparativeAnalysis object
            
        Returns:
            bytes: PPTX file content
        """
        prs = Presentation()
        prs.slide_width = PptInches(10)
        prs.slide_height = PptInches(7.5)
        
        # Slide 1: Title
        title_slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(title_slide_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = "Research Papers Comparative Analysis"
        subtitle.text = f"Analysis of {analysis.total_papers} Research Papers"
        
        # Slide 2: Executive Summary
        bullet_slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(bullet_slide_layout)
        shapes = slide.shapes
        
        title_shape = shapes.title
        body_shape = shapes.placeholders[1]
        
        title_shape.text = "Executive Summary"
        
        tf = body_shape.text_frame
        tf.text = f"Total Papers Analyzed: {analysis.total_papers}"
        
        if analysis.common_themes:
            p = tf.add_paragraph()
            p.text = "Common Themes:"
            p.level = 0
            for theme in analysis.common_themes[:5]:  # Limit to 5
                p = tf.add_paragraph()
                p.text = theme
                p.level = 1
        
        # Slide 3: Key Findings Synthesis
        if analysis.key_findings_synthesis:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Synthesized Key Findings"
            
            tf = body_shape.text_frame
            tf.text = analysis.key_findings_synthesis[:500]  # Limit length
        
        # Slide 4: Methodologies Comparison
        if analysis.methodologies_comparison:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Methodologies Comparison"
            
            tf = body_shape.text_frame
            tf.text = analysis.methodologies_comparison[:500]
        
        # Slide 5: Areas of Consensus
        if analysis.consensus_areas:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Areas of Consensus"
            
            tf = body_shape.text_frame
            tf.text = "Key areas where papers agree:"
            
            for area in analysis.consensus_areas[:6]:
                p = tf.add_paragraph()
                p.text = area
                p.level = 0
        
        # Slide 6: Contradictions
        if analysis.contradictions:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Contradictions and Divergences"
            
            tf = body_shape.text_frame
            tf.text = "Areas of disagreement:"
            
            for contradiction in analysis.contradictions[:6]:
                p = tf.add_paragraph()
                p.text = contradiction
                p.level = 0
        
        # Slide 7: Research Gaps
        if analysis.research_gaps:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Identified Research Gaps"
            
            tf = body_shape.text_frame
            tf.text = "Opportunities for future research:"
            
            for gap in analysis.research_gaps[:6]:
                p = tf.add_paragraph()
                p.text = gap
                p.level = 0
        
        # Slide 8: Future Directions
        if analysis.future_directions:
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = "Future Research Directions"
            
            tf = body_shape.text_frame
            tf.text = "Recommended next steps:"
            
            for direction in analysis.future_directions[:6]:
                p = tf.add_paragraph()
                p.text = direction
                p.level = 0
        
        # Slides for Individual Papers (Summary)
        for i, paper in enumerate(analysis.paper_summaries[:10], 1):  # Limit to 10 papers
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            
            title_shape.text = f"Paper {i}: {paper.metadata.title[:60]}"
            
            tf = body_shape.text_frame
            
            # Authors and year
            authors_text = ', '.join(paper.metadata.authors[:3]) if paper.metadata.authors else 'Unknown'
            if len(paper.metadata.authors) > 3:
                authors_text += ' et al.'
            tf.text = f"{authors_text} ({paper.metadata.publication_year})"
            
            # Key findings
            if paper.key_findings:
                p = tf.add_paragraph()
                p.text = "Key Findings:"
                p.level = 0
                
                for finding in paper.key_findings[:4]:  # Limit to 4
                    p = tf.add_paragraph()
                    p.text = finding[:150]  # Truncate long findings
                    p.level = 1
        
        # Save to bytes
        file_stream = io.BytesIO()
        prs.save(file_stream)
        file_stream.seek(0)
        return file_stream.read()
