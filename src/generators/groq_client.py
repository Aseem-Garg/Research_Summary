"""Groq API client for fast LLM inference."""
import os
import time
import random
import logging
from typing import Optional, List
from pathlib import Path
from groq import Groq

logger = logging.getLogger(__name__)


class GroqAPIError(Exception):
    """Exception for Groq API errors."""
    pass


class GroqClient:
    """Wrapper for Groq API interactions with automatic model fallback."""
    
    # List of models to try in order when rate limits are hit
    FALLBACK_MODELS = [
        "llama-3.3-70b-versatile",      # Primary: Best quality
        "mixtral-8x7b-32768",           # Fallback 1: Good for long context
        "llama-3.1-8b-instant",         # Fallback 2: Fast and efficient
        "gemma2-9b-it",                 # Fallback 3: Smaller, very fast
        "llama3-70b-8192",              # Fallback 4: Alternative large model
    ]
    
    def __init__(self, api_key: Optional[str] = None, model: str = "llama-3.3-70b-versatile"):
        """Initialize Groq client.
        
        Args:
            api_key: Groq API key (default: from GROQ_API_KEY env var or Groq_API file)
            model: Model name (default: llama-3.3-70b-versatile)
        """
        # Try to get API key from multiple sources
        self.api_key = api_key or os.environ.get("GROQ_API_KEY") or self._read_api_key_from_file()
        
        if not self.api_key:
            raise GroqAPIError(
                "Groq API key not found. Set GROQ_API_KEY environment variable, "
                "pass api_key parameter, or create src/Groq_API file."
            )
        
        self.client = Groq(api_key=self.api_key)
        self.model = model
        self.current_model_index = 0
        self.max_retries = 3
        self.inference_config = {
            "temperature": 0.3
        }
        
        # Set initial model index
        if model in self.FALLBACK_MODELS:
            self.current_model_index = self.FALLBACK_MODELS.index(model)
        else:
            self.FALLBACK_MODELS.insert(0, model)
            self.current_model_index = 0
    
    def _read_api_key_from_file(self) -> Optional[str]:
        """Read API key from Groq_API file."""
        try:
            # Try multiple possible locations
            possible_paths = [
                Path(__file__).parent / "Groq_API",  # Same directory as this file
                Path("src/Groq_API"),                 # Relative to project root
                Path("Groq_API"),                     # Project root
            ]
            
            for path in possible_paths:
                if path.exists():
                    content = path.read_text().strip()
                    # Parse the file content (format: Groq_API: "key")
                    if ":" in content:
                        key = content.split(":", 1)[1].strip().strip('"').strip("'")
                        logger.info(f"API key loaded from file: {path}")
                        return key
                    else:
                        # If no colon, assume the whole content is the key
                        return content.strip('"').strip("'")
            
            return None
        except Exception as e:
            logger.warning(f"Could not read API key from file: {e}")
            return None
    
    def invoke_model(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
        """Invoke the Groq model with retry logic and automatic fallback.
        
        Args:
            prompt: The prompt to send to the model
            max_tokens: Maximum tokens to generate
            temperature: Temperature for generation (0.0-1.0)
            
        Returns:
            str: Generated text response
        """
        return self._call_with_retry_and_fallback(prompt, max_tokens, temperature)
    
    def _call_with_retry_and_fallback(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """Call Groq API with retry logic and automatic model fallback on rate limits."""
        
        # Try current model with retries
        while self.current_model_index < len(self.FALLBACK_MODELS):
            current_model = self.FALLBACK_MODELS[self.current_model_index]
            
            try:
                logger.info(f"Attempting with model: {current_model}")
                return self._call_with_retry(prompt, max_tokens, temperature, current_model)
                
            except GroqAPIError as e:
                error_str = str(e)
                
                # Check if it's a rate limit error or decommissioned model
                if "rate_limit_exceeded" in error_str or "429" in error_str or "model_decommissioned" in error_str or "decommissioned" in error_str:
                    if "rate_limit" in error_str:
                        logger.warning(f"Rate limit hit for model: {current_model}")
                    else:
                        logger.warning(f"Model decommissioned: {current_model}")
                    
                    # Try next model
                    self.current_model_index += 1
                    
                    if self.current_model_index < len(self.FALLBACK_MODELS):
                        next_model = self.FALLBACK_MODELS[self.current_model_index]
                        logger.info(f"🔄 Switching to fallback model: {next_model}")
                        print(f"\n🔄 Automatically switching to: {next_model}\n")
                        continue
                    else:
                        raise GroqAPIError(
                            "All Groq models have reached their rate limits or are unavailable. "
                            "Please wait or switch to Ollama (set LLM_PROVIDER=ollama)"
                        )
                else:
                    # Not a rate limit or decommission error, re-raise
                    raise
        
        raise GroqAPIError("All fallback models exhausted")
    
    def _call_with_retry(self, prompt: str, max_tokens: int, temperature: float, model: str) -> str:
        """Call Groq API with exponential backoff retry for a specific model."""
        last_error = None
        
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Groq API call - model: {model}, attempt: {attempt + 1}")
                
                response = self._invoke_model(prompt, max_tokens, temperature, model)
                
                logger.info(f"Groq API call successful")
                return response
                
            except Exception as e:
                last_error = e
                error_str = str(e)
                
                # If rate limit or decommissioned error, don't retry - let fallback handle it
                if "rate_limit_exceeded" in error_str or "429" in error_str or "decommissioned" in error_str:
                    raise GroqAPIError(f"Groq API error: {str(e)}")
                
                # For other errors, retry with backoff
                if attempt < self.max_retries - 1:
                    wait_time = (2 ** attempt) + random.uniform(0, 1)
                    logger.warning(f"Groq API call failed, retrying in {wait_time:.2f}s: {str(e)}")
                    time.sleep(wait_time)
        
        raise GroqAPIError(f"Failed after {self.max_retries} retries: {str(last_error)}")
    
    def _invoke_model(self, prompt: str, max_tokens: int, temperature: float, model: str) -> str:
        """Make the actual API call to Groq with specified model."""
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=model,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            
            if chat_completion.choices and len(chat_completion.choices) > 0:
                return chat_completion.choices[0].message.content
            
            raise GroqAPIError("Empty response from Groq")
            
        except Exception as e:
            raise GroqAPIError(f"Groq API error: {str(e)}")
    
    def check_connection(self) -> bool:
        """Check if Groq API key is valid.
        
        Returns:
            bool: True if connection is successful
        """
        try:
            # Make a minimal test call
            self.client.chat.completions.create(
                messages=[{"role": "user", "content": "test"}],
                model=self.FALLBACK_MODELS[self.current_model_index],
                max_tokens=5,
            )
            return True
            
        except Exception as e:
            logger.error(f"Cannot connect to Groq: {e}")
            logger.error("Check your GROQ_API_KEY environment variable")
            return False
    
    def get_current_model(self) -> str:
        """Get the currently active model name."""
        return self.FALLBACK_MODELS[self.current_model_index]
    
    def get_available_models(self) -> List[str]:
        """Get list of all available fallback models."""
        return self.FALLBACK_MODELS.copy()
