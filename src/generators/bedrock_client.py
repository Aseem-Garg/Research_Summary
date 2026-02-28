"""AWS Bedrock client for LLM interactions."""
import json
import time
import random
import logging
from typing import Optional

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class BedrockAPIError(Exception):
    """Exception for Bedrock API errors."""
    pass


class BedrockClient:
    """Wrapper for AWS Bedrock API interactions."""
    
    def __init__(self, region: str = "us-east-1", model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0"):
        self.region_name = region
        self.model_id = model_id
        self.client = boto3.client("bedrock-runtime", region_name=region)
        self.max_retries = 3
        self.inference_config = {
            "maxTokens": 4096,
            "temperature": 0.3
        }
    
    def invoke_model(self, prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
        """Invoke the Bedrock model with retry logic."""
        return self._call_with_retry(prompt, max_tokens, temperature)
    
    def _call_with_retry(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """Call Bedrock API with exponential backoff retry."""
        last_error = None
        
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Bedrock API call - model: {self.model_id}, attempt: {attempt + 1}")
                
                response = self._invoke_model(prompt, max_tokens, temperature)
                
                logger.info(f"Bedrock API call successful")
                return response
                
            except (ClientError, BedrockAPIError) as e:
                last_error = e
                if attempt < self.max_retries - 1:
                    wait_time = (2 ** attempt) + random.uniform(0, 1)
                    logger.warning(f"Bedrock API call failed, retrying in {wait_time:.2f}s: {str(e)}")
                    time.sleep(wait_time)
        
        raise BedrockAPIError(f"Failed after {self.max_retries} retries: {str(last_error)}")
    
    def _invoke_model(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """Make the actual API call to Bedrock."""
        try:
            request_body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": max_tokens,
                "temperature": temperature,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
            
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(request_body),
                contentType="application/json",
                accept="application/json"
            )
            
            response_body = json.loads(response["body"].read())
            
            if "content" in response_body and len(response_body["content"]) > 0:
                return response_body["content"][0]["text"]
            
            raise BedrockAPIError("Empty response from Bedrock")
            
        except ClientError as e:
            error_code = e.response.get("Error", {}).get("Code", "Unknown")
            error_message = e.response.get("Error", {}).get("Message", str(e))
            raise BedrockAPIError(f"Bedrock API error ({error_code}): {error_message}")
