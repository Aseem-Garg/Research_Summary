"""Flask web application for Research LLM."""
import os
import tempfile
import shutil
import json
import base64
from datetime import datetime
from typing import Generator

from flask import Flask, request, jsonify, Response, render_template, send_file
from werkzeug.utils import secure_filename

from src.processors import PDFProcessor
from src.generators import OllamaClient, ResearchAnalyzer
from src.generators.groq_client import GroqClient
from src.generators.report_generator import ReportGenerator
from src.models import ProcessingStatus

# Create Flask application
template_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates')
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max total
ALLOWED_EXTENSIONS = {'pdf'}


def allowed_file(filename: str) -> bool:
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Serve the main upload interface."""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze_papers():
    """Analyze multiple research papers with progress updates."""
    files = request.files.getlist('files')
    
    if not files or all(f.filename == '' for f in files):
        return jsonify({
            'error': 'No files provided',
            'message': 'Please upload at least one PDF file'
        }), 400
    
    # Filter and validate files
    valid_files = []
    for file in files:
        if file.filename != '':
            if not allowed_file(file.filename):
                return jsonify({
                    'error': 'Invalid file format',
                    'message': f'File {file.filename} is not a PDF. Only PDF files are supported.'
                }), 400
            valid_files.append(file)
    
    if not valid_files:
        return jsonify({
            'error': 'No valid files',
            'message': 'Please upload at least one PDF file'
        }), 400
    
    # Create temp directory and save files
    temp_dir = tempfile.mkdtemp(prefix='research_llm_')
    file_paths = []
    filenames = []
    
    for file in valid_files:
        filename = secure_filename(file.filename)
        file_path = os.path.join(temp_dir, filename)
        file.save(file_path)
        file_paths.append(file_path)
        filenames.append(filename)
    
    def generate_progress_stream() -> Generator[str, None, None]:
        """Generator for SSE progress updates."""
        started_at = datetime.now()
        
        try:
            # Calculate total steps: extraction + analysis + comparison + 1 report
            total_steps = len(file_paths) * 2 + 2  # extract each, analyze each, compare, docx
            current_step = 0
            
            # Stage 1: Extract PDFs
            print(f"[SSE] Stage 1: Extracting {len(file_paths)} PDF(s)...")
            pdf_processor = PDFProcessor()
            papers_data = []
            
            for i, (fpath, fname) in enumerate(zip(file_paths, filenames), 1):
                current_step += 1
                print(f"[SSE] Extracting PDF {i}/{len(file_paths)}: {fname}")
                yield format_sse_event({
                    'stage': 'extracting',
                    'current_step': current_step,
                    'total_steps': total_steps,
                    'message': f'Extracting {fname} ({i}/{len(file_paths)})...',
                    'percentage': int((current_step / total_steps) * 100)
                })
                
                paper_data = pdf_processor.process(fpath, fname)
                papers_data.append(paper_data)
            
            print(f"[SSE] Extracted {len(papers_data)} papers")
            
            # Stage 2: Analyze each paper
            print(f"[SSE] Stage 2: Analyzing papers with LLM...")
            
            # Initialize LLM client based on environment variable (default: groq)
            llm_provider = os.environ.get('LLM_PROVIDER', 'groq').lower()
            
            if llm_provider == 'groq':
                print(f"[SSE] Using Groq API for analysis")
                client = GroqClient()
            else:
                print(f"[SSE] Using Ollama for analysis")
                client = OllamaClient()
            
            analyzer = ResearchAnalyzer(client=client)
            paper_summaries = []
            
            for i, (paper_data, fname) in enumerate(zip(papers_data, filenames), 1):
                current_step += 1
                print(f"[SSE] Analyzing paper {i}/{len(papers_data)}: {fname}")
                yield format_sse_event({
                    'stage': 'analyzing',
                    'current_step': current_step,
                    'total_steps': total_steps,
                    'message': f'Analyzing {fname} with AI ({i}/{len(file_paths)})...',
                    'percentage': int((current_step / total_steps) * 100)
                })
                
                summary = analyzer.analyze_paper(paper_data, fname)
                paper_summaries.append(summary)
            
            print(f"[SSE] Analyzed {len(paper_summaries)} papers")
            
            # Stage 3: Comparative analysis
            current_step += 1
            print(f"[SSE] Stage 3: Performing comparative analysis...")
            yield format_sse_event({
                'stage': 'comparing',
                'current_step': current_step,
                'total_steps': total_steps,
                'message': 'Performing comparative analysis across all papers...',
                'percentage': int((current_step / total_steps) * 100)
            })
            
            comparative_analysis = analyzer.comparative_analysis(paper_summaries)
            print(f"[SSE] Comparative analysis complete")
            
            # Stage 4: Generate Word report
            current_step += 1
            print(f"[SSE] Stage 4: Generating Word report...")
            yield format_sse_event({
                'stage': 'generating_docx',
                'current_step': current_step,
                'total_steps': total_steps,
                'message': 'Generating Word document...',
                'percentage': int((current_step / total_steps) * 100)
            })
            
            report_gen = ReportGenerator()
            docx_bytes = report_gen.generate_docx_report(comparative_analysis)
            print(f"[SSE] Word report generated: {len(docx_bytes)} bytes")
            
            # Encode report as base64
            docx_base64 = base64.b64encode(docx_bytes).decode('utf-8')
            
            # Calculate processing time
            completed_at = datetime.now()
            duration = completed_at - started_at
            processing_time = f"{duration.total_seconds():.1f} seconds"
            
            print(f"[SSE] Processing complete in {processing_time}")
            
            # Send completion event with Word document
            completion_data = {
                'stage': 'complete',
                'message': f'Analysis complete! Processed {len(file_paths)} papers in {processing_time}',
                'processing_time': processing_time,
                'total_papers': len(file_paths),
                'docx_filename': 'research_analysis_report.docx',
                'docx_data': docx_base64,
                'percentage': 100
            }
            
            yield format_sse_event(completion_data, event_type='complete')
            print(f"[SSE] Complete event sent")
            
        except Exception as e:
            print(f"[SSE] ERROR: {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            yield format_sse_event({
                'error': str(e),
                'message': 'An error occurred during analysis'
            }, event_type='error')
        
        finally:
            # Cleanup
            if temp_dir and os.path.exists(temp_dir):
                try:
                    shutil.rmtree(temp_dir)
                except Exception:
                    pass
    
    return Response(
        generate_progress_stream(),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'X-Accel-Buffering': 'no'
        }
    )


def format_sse_event(data: dict, event_type: str = "progress") -> str:
    """Format data as Server-Sent Event."""
    json_data = json.dumps(data)
    return f"event: {event_type}\ndata: {json_data}\n\n"


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'research-llm'
    })


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file size exceeded error."""
    return jsonify({
        'error': 'Files too large',
        'message': 'Total file size exceeds 100MB limit'
    }), 413


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('DEBUG', 'false').lower() == 'true'
    
    print(f"Starting Research LLM on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
