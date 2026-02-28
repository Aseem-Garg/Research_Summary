"""Research paper analyzer using Ollama (local LLM) or Groq (cloud API)."""
import json
import re
from typing import List, Dict, Union
from src.models import PaperSummary, PaperMetadata, ComparativeAnalysis
from .ollama_client import OllamaClient
from .groq_client import GroqClient


class ResearchAnalyzer:
    """Analyzes research papers using local LLM via Ollama or cloud API via Groq."""
    
    MAX_TOKENS_PER_CHUNK = 15000  # Characters, roughly 3750 tokens
    
    def __init__(self, client: Union[OllamaClient, GroqClient] = None):
        self.client = client or OllamaClient()
    
    def analyze_paper(self, paper_data: Dict, filename: str) -> PaperSummary:
        """Analyze a single research paper.
        
        Args:
            paper_data: Dictionary with paper content and metadata
            filename: Original filename
            
        Returns:
            PaperSummary object
        """
        full_text = paper_data['full_text']
        metadata = paper_data['metadata']
        
        # Chunk if necessary
        if len(full_text) > self.MAX_TOKENS_PER_CHUNK:
            chunks = self._chunk_text(full_text)
            summaries = []
            for chunk in chunks:
                summary = self._analyze_chunk(chunk, metadata)
                summaries.append(summary)
            return self._merge_paper_summaries(summaries, metadata)
        else:
            return self._analyze_chunk(full_text, metadata)
    
    def comparative_analysis(self, paper_summaries: List[PaperSummary]) -> ComparativeAnalysis:
        """Perform comparative analysis across multiple papers.
        
        Args:
            paper_summaries: List of individual paper summaries
            
        Returns:
            ComparativeAnalysis object
        """
        # Build prompt with all paper summaries
        prompt = self._build_comparative_prompt(paper_summaries)
        response = self.client.invoke_model(prompt, max_tokens=4096, temperature=0.4)
        
        return self._parse_comparative_response(response, paper_summaries)
    
    def _chunk_text(self, text: str) -> List[str]:
        """Split text into chunks."""
        chunks = []
        current_chunk = ""
        
        pages = text.split("--- PAGE")
        
        for page in pages:
            if not page.strip():
                continue
            
            page_content = "--- PAGE" + page
            
            if len(current_chunk) + len(page_content) <= self.MAX_TOKENS_PER_CHUNK:
                current_chunk += page_content
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = page_content
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks if chunks else [text[:self.MAX_TOKENS_PER_CHUNK]]
    
    def _analyze_chunk(self, text: str, metadata: PaperMetadata) -> PaperSummary:
        """Analyze a chunk of paper text."""
        prompt = f"""You are an expert research analyst. Analyze this research paper and extract key information.

Paper Title: {metadata.title}
Authors: {', '.join(metadata.authors) if metadata.authors else 'Not specified'}

Paper Content:
{text}

Provide a comprehensive analysis in JSON format:
{{
    "title": "Extracted or refined paper title",
    "authors": ["Author 1", "Author 2"],
    "publication_year": "Year",
    "journal": "Journal name if found",
    "doi": "DOI if found",
    "abstract": "Paper abstract or summary",
    "keywords": ["keyword1", "keyword2"],
    "key_findings": ["Finding 1", "Finding 2", "Finding 3"],
    "methodology": "Description of research methodology",
    "results": "Summary of main results",
    "conclusions": "Main conclusions",
    "limitations": ["Limitation 1", "Limitation 2"],
    "future_work": ["Future direction 1", "Future direction 2"],
    "research_gap": "What gap this research addresses"
}}

Respond ONLY with valid JSON."""

        response = self.client.invoke_model(prompt, max_tokens=4096)
        return self._parse_paper_response(response, metadata)
    
    def _parse_paper_response(self, response: str, metadata: PaperMetadata) -> PaperSummary:
        """Parse LLM response into PaperSummary."""
        try:
            json_match = re.search(r'\{[\s\S]*\}', response)
            if json_match:
                data = json.loads(json_match.group())
            else:
                data = json.loads(response)
        except json.JSONDecodeError:
            # Return empty summary with metadata
            return PaperSummary(metadata=metadata)
        
        # Update metadata with extracted info
        updated_metadata = PaperMetadata(
            filename=metadata.filename,
            title=data.get('title', metadata.title),
            authors=data.get('authors', metadata.authors),
            publication_year=data.get('publication_year', metadata.publication_year),
            journal=data.get('journal', 'Not extracted'),
            doi=data.get('doi', 'Not extracted'),
            abstract=data.get('abstract', 'Not extracted'),
            keywords=data.get('keywords', []),
            total_pages=metadata.total_pages
        )
        
        return PaperSummary(
            metadata=updated_metadata,
            key_findings=data.get('key_findings', []),
            methodology=data.get('methodology', 'Not extracted'),
            results=data.get('results', 'Not extracted'),
            conclusions=data.get('conclusions', 'Not extracted'),
            limitations=data.get('limitations', []),
            future_work=data.get('future_work', []),
            research_gap=data.get('research_gap', 'Not extracted')
        )
    
    def _merge_paper_summaries(self, summaries: List[PaperSummary], metadata: PaperMetadata) -> PaperSummary:
        """Merge multiple chunk summaries into one."""
        if not summaries:
            return PaperSummary(metadata=metadata)
        
        merged = summaries[0]
        
        for summary in summaries[1:]:
            # Merge key findings
            if summary.key_findings:
                for finding in summary.key_findings:
                    if finding not in merged.key_findings:
                        merged.key_findings.append(finding)
            
            # Merge limitations
            if summary.limitations:
                for limitation in summary.limitations:
                    if limitation not in merged.limitations:
                        merged.limitations.append(limitation)
            
            # Merge future work
            if summary.future_work:
                for work in summary.future_work:
                    if work not in merged.future_work:
                        merged.future_work.append(work)
            
            # Update fields if they were "Not extracted" in first chunk
            if merged.methodology == "Not extracted" and summary.methodology != "Not extracted":
                merged.methodology = summary.methodology
            
            if merged.results == "Not extracted" and summary.results != "Not extracted":
                merged.results = summary.results
            
            if merged.conclusions == "Not extracted" and summary.conclusions != "Not extracted":
                merged.conclusions = summary.conclusions
        
        return merged
    
    def _build_comparative_prompt(self, papers: List[PaperSummary]) -> str:
        """Build prompt for comparative analysis."""
        papers_text = ""
        for i, paper in enumerate(papers, 1):
            papers_text += f"\n\n=== PAPER {i}: {paper.metadata.title} ===\n"
            papers_text += f"Authors: {', '.join(paper.metadata.authors)}\n"
            papers_text += f"Year: {paper.metadata.publication_year}\n"
            papers_text += f"\nKey Findings:\n"
            for finding in paper.key_findings:
                papers_text += f"- {finding}\n"
            papers_text += f"\nMethodology: {paper.methodology}\n"
            papers_text += f"\nConclusions: {paper.conclusions}\n"
            papers_text += f"\nResearch Gap: {paper.research_gap}\n"
        
        prompt = f"""You are an expert research analyst. Perform a comprehensive comparative analysis of these {len(papers)} research papers.

{papers_text}

Provide a detailed comparative analysis in JSON format:
{{
    "common_themes": ["Theme 1", "Theme 2", "Theme 3"],
    "methodologies_comparison": "Comparison of methodologies used across papers",
    "key_findings_synthesis": "Synthesized overview of key findings across all papers",
    "research_gaps": ["Gap 1", "Gap 2"],
    "contradictions": ["Any contradictory findings between papers"],
    "consensus_areas": ["Areas where papers agree"],
    "future_directions": ["Suggested future research directions based on all papers"]
}}

Respond ONLY with valid JSON."""

        return prompt
    
    def _parse_comparative_response(self, response: str, papers: List[PaperSummary]) -> ComparativeAnalysis:
        """Parse comparative analysis response."""
        try:
            json_match = re.search(r'\{[\s\S]*\}', response)
            if json_match:
                data = json.loads(json_match.group())
            else:
                data = json.loads(response)
        except json.JSONDecodeError:
            return ComparativeAnalysis(
                total_papers=len(papers),
                paper_summaries=papers
            )
        
        return ComparativeAnalysis(
            total_papers=len(papers),
            common_themes=data.get('common_themes', []),
            methodologies_comparison=data.get('methodologies_comparison', ''),
            key_findings_synthesis=data.get('key_findings_synthesis', ''),
            research_gaps=data.get('research_gaps', []),
            contradictions=data.get('contradictions', []),
            consensus_areas=data.get('consensus_areas', []),
            future_directions=data.get('future_directions', []),
            paper_summaries=papers
        )
