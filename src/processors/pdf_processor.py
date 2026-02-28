"""PDF processor for extracting content from research papers."""
import fitz  # PyMuPDF
from typing import List, Dict
from src.models import PaperMetadata


class PDFProcessor:
    """Extracts text and metadata from PDF research papers."""
    
    def process(self, file_path: str, filename: str) -> Dict[str, any]:
        """Process a PDF file and extract all content.
        
        Args:
            file_path: Path to the PDF file
            filename: Original filename
            
        Returns:
            Dictionary with metadata and content
        """
        doc = fitz.open(file_path)
        
        # Extract metadata
        metadata = self._extract_metadata(doc, filename)
        
        # Extract full text content
        full_text = ""
        pages_content = []
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text()
            pages_content.append({
                'page_number': page_num + 1,
                'text': text
            })
            full_text += f"\n--- PAGE {page_num + 1} ---\n{text}"
        
        doc.close()
        
        return {
            'metadata': metadata,
            'full_text': full_text,
            'pages': pages_content,
            'total_pages': len(pages_content)
        }
    
    def _extract_metadata(self, doc: fitz.Document, filename: str) -> PaperMetadata:
        """Extract metadata from PDF document.
        
        Args:
            doc: PyMuPDF document object
            filename: Original filename
            
        Returns:
            PaperMetadata object
        """
        pdf_metadata = doc.metadata
        
        # Try to extract title from metadata or first page
        title = pdf_metadata.get('title', 'Not extracted')
        if not title or title == 'Not extracted':
            # Try to get from first page (usually the title is prominent)
            if len(doc) > 0:
                first_page_text = doc[0].get_text()
                lines = [line.strip() for line in first_page_text.split('\n') if line.strip()]
                if lines:
                    title = lines[0][:200]  # First line, max 200 chars
        
        # Extract author from metadata
        author = pdf_metadata.get('author', '')
        authors = [author] if author else []
        
        return PaperMetadata(
            filename=filename,
            title=title,
            authors=authors,
            publication_year=pdf_metadata.get('creationDate', '')[:4] if pdf_metadata.get('creationDate') else 'Not extracted',
            total_pages=len(doc)
        )
