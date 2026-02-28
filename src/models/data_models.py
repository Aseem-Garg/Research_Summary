"""Data models for Research LLM application."""
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime


@dataclass
class PaperMetadata:
    """Metadata extracted from a research paper."""
    filename: str
    title: str = "Not extracted"
    authors: List[str] = field(default_factory=list)
    publication_year: str = "Not extracted"
    journal: str = "Not extracted"
    doi: str = "Not extracted"
    abstract: str = "Not extracted"
    keywords: List[str] = field(default_factory=list)
    total_pages: int = 0


@dataclass
class PaperSection:
    """A section from a research paper."""
    section_name: str
    content: str
    page_numbers: List[int] = field(default_factory=list)


@dataclass
class PaperSummary:
    """Comprehensive summary of a research paper."""
    metadata: PaperMetadata
    key_findings: List[str] = field(default_factory=list)
    methodology: str = "Not extracted"
    results: str = "Not extracted"
    conclusions: str = "Not extracted"
    limitations: List[str] = field(default_factory=list)
    future_work: List[str] = field(default_factory=list)
    citations_count: int = 0
    research_gap: str = "Not extracted"


@dataclass
class ComparativeAnalysis:
    """Comparative analysis across multiple papers."""
    total_papers: int
    common_themes: List[str] = field(default_factory=list)
    methodologies_comparison: str = ""
    key_findings_synthesis: str = ""
    research_gaps: List[str] = field(default_factory=list)
    contradictions: List[str] = field(default_factory=list)
    consensus_areas: List[str] = field(default_factory=list)
    future_directions: List[str] = field(default_factory=list)
    paper_summaries: List[PaperSummary] = field(default_factory=list)


@dataclass
class ProcessingStatus:
    """Processing status for progress tracking."""
    stage: str
    current_step: int
    total_steps: int
    message: str
    started_at: datetime
    completed_at: Optional[datetime] = None
