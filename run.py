#!/usr/bin/env python
"""Entry point for running the Research LLM App locally."""
import argparse
import os
import sys
from pathlib import Path


def load_groq_api_key():
    """Load Groq API key from Groq_API file."""
    try:
        # Try multiple possible locations
        possible_paths = [
            Path("src/Groq_API"),
            Path("Groq_API"),
            Path(__file__).parent / "src" / "Groq_API",
        ]
        
        for path in possible_paths:
            if path.exists():
                content = path.read_text().strip()
                # Parse the file content (format: Groq_API: "key")
                if ":" in content:
                    key = content.split(":", 1)[1].strip().strip('"').strip("'")
                    return key
                else:
                    # If no colon, assume the whole content is the key
                    return content.strip('"').strip("'")
        
        return None
    except Exception as e:
        print(f"Warning: Could not read API key from file: {e}")
        return None


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description='Run the Research LLM App locally.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
        python run.py                    Run on default port 5001
        python run.py --port 8080        Run on port 8080
    python run.py -p 8080 --debug    Run on port 8080 with debug mode
        """
    )
    
    parser.add_argument(
        '-p', '--port',
        type=int,
        default=None,
        help='Port number to run the server on (default: 5001 or PORT env var)'
    )
    
    parser.add_argument(
        '--debug',
        action='store_true',
        default=None,
        help='Enable debug mode (default: false or DEBUG env var)'
    )
    
    parser.add_argument(
        '--host',
        type=str,
        default='127.0.0.1',
        help='Host to bind to (default: 127.0.0.1)'
    )
    
    return parser.parse_args()


def get_port(args):
    """Determine the port to use from args or environment."""
    if args.port is not None:
        return args.port
    
    env_port = os.environ.get('PORT')
    if env_port:
        try:
            return int(env_port)
        except ValueError:
            print(f"Warning: Invalid PORT environment variable '{env_port}', using default 5001")

    return 5001


def get_debug_mode(args):
    """Determine debug mode from args or environment."""
    if args.debug is not None:
        return args.debug
    
    return os.environ.get('DEBUG', 'false').lower() == 'true'


def print_startup_message(host, port, debug):
    """Print a user-friendly startup message with access URL."""
    if host == '0.0.0.0':
        display_host = 'localhost'
    else:
        display_host = host
    
    url = f"http://{display_host}:{port}"
    llm_provider = os.environ.get('LLM_PROVIDER', 'ollama')
    
    print()
    print("=" * 60)
    print("  Research LLM - Multi-Paper Analysis")
    print("=" * 60)
    print()
    print(f"  Access URL: {url}")
    print()
    print(f"  Port: {port}")
    print(f"  Debug Mode: {'Enabled' if debug else 'Disabled'}")
    print(f"  LLM Provider: {llm_provider.upper()}")
    print()
    print("  Press Ctrl+C to stop the server")
    print("=" * 60)
    print()


def main():
    """Main entry point for running the application."""
    args = parse_arguments()
    
    port = get_port(args)
    debug = get_debug_mode(args)
    host = args.host
    
    # Set Groq as default LLM provider and load API key from file
    if 'LLM_PROVIDER' not in os.environ:
        os.environ['LLM_PROVIDER'] = 'groq'
        print("Setting LLM Provider to: groq")
    
    # Load Groq API key from file if not already set
    if 'GROQ_API_KEY' not in os.environ:
        api_key = load_groq_api_key()
        if api_key:
            os.environ['GROQ_API_KEY'] = api_key
            print(f"Loaded Groq API key from file: {api_key[:10]}...")
        else:
            print("Warning: Could not load Groq API key from file")
            print("Will attempt to use Groq client's file loading mechanism")
    
    try:
        from src.app import app
    except ImportError as e:
        print(f"Error: Could not import Flask application: {e}")
        print("Make sure you are running from the project root directory")
        print("and all dependencies are installed (pip install -r requirements.txt)")
        sys.exit(1)
    
    print_startup_message(host, port, debug)
    
    try:
        app.run(host=host, port=port, debug=debug)
    except OSError as e:
        if "Address already in use" in str(e) or "10048" in str(e):
            print(f"\nError: Port {port} is already in use.")
            print(f"Try running with a different port: python run.py --port {port + 1}")
            sys.exit(1)
        raise


if __name__ == '__main__':
    main()
