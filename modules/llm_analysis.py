"""
LLM-Based Semantic Analysis (Layer 2)
Sends structured prompts to LLM for deep semantic understanding
Supports OpenAI, Anthropic, and Groq APIs
"""

import json
import time
from typing import Dict, Optional
import requests
from groq import Groq
from config import (
    LLM_ENABLED,
    LLM_PROVIDER,
    LLM_API_KEY,
    LLM_MODELS,
    LLM_TIMEOUT,
    LLM_MAX_RETRIES,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
    GROQ_FALLBACK_MODEL
)


class LLMAnalyzer:
    """
    LLM-based semantic analyzer for speech evaluation
    """
    
    def __init__(self):
        """Initialize LLM analyzer"""
        self.enabled = LLM_ENABLED and LLM_API_KEY is not None
        self.provider = LLM_PROVIDER if self.enabled else "none"
        self.api_key = LLM_API_KEY
        self.timeout = LLM_TIMEOUT
        self.max_retries = LLM_MAX_RETRIES
        self.temperature = LLM_TEMPERATURE
        self.max_tokens = LLM_MAX_TOKENS
        
        # Select model based on provider
        self.model = LLM_MODELS.get(self.provider, "gpt-4o-mini")
        
        # Groq-specific settings
        self.groq_fallback_model = GROQ_FALLBACK_MODEL if self.provider == "groq" else None
        
        # Initialize Groq client if using Groq
        self.groq_client = None
        if self.provider == "groq" and self.api_key:
            self.groq_client = Groq(api_key=self.api_key)
            print(f"✓ Groq client initialized")
            print(f"  Primary model: {self.model}")
            print(f"  Fallback model: {self.groq_fallback_model}")
            print(f"  Temperature: {self.temperature}")
            print(f"  Max tokens: {self.max_tokens}")
        
        # API endpoints (for REST-based providers)
        self.endpoints = {
            "openai": "https://api.openai.com/v1/chat/completions",
            "anthropic": "https://api.anthropic.com/v1/messages"
        }
        
        if not self.enabled:
            print("⚠️  LLM analysis disabled (no API key or LLM_ENABLED=False)")
            print("   System will use deterministic-only scoring")
    
    def analyze(self, transcript: str, deterministic_metrics: Dict) -> Dict:
        """
        Analyze transcript using LLM for semantic understanding
        
        Args:
            transcript: The speech transcript
            deterministic_metrics: Metrics from Layer 1 (rule-based)
            
        Returns:
            Dictionary with LLM analysis results
        """
        if not self.enabled:
            return self._get_fallback_response("LLM disabled")
        
        # Build structured prompt
        prompt = self._build_prompt(transcript, deterministic_metrics)
        
        # Try to get LLM response with retries
        for attempt in range(self.max_retries):
            try:
                start_time = time.time()
                response = self._call_llm(prompt)
                response_time = time.time() - start_time
                
                # Parse and validate response
                parsed = self._parse_response(response)
                
                if parsed:
                    parsed["available"] = True
                    parsed["response_time"] = round(response_time, 2)
                    parsed["provider"] = self.provider
                    parsed["model"] = self.model
                    return parsed
                
            except Exception as e:
                print(f"⚠️  LLM attempt {attempt + 1} failed: {str(e)}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
        
        # All retries failed
        return self._get_fallback_response("LLM failed after retries")
    
    def _build_prompt(self, transcript: str, metrics: Dict) -> str:
        """
        Build structured prompt for LLM analysis
        """
        word_count = metrics.get("word_count", 0)
        grammar_score = metrics.get("grammar_score", 0)
        structural_errors = metrics.get("structural_error_count", 0)
        vocab_score = metrics.get("vocabulary_score", 0)
        
        prompt = f"""You are an expert speech evaluator with expertise in linguistics and communication. Analyze the following transcript and return ONLY valid JSON (no markdown, no extra formatting).

TRANSCRIPT:
"{transcript}"

DETERMINISTIC ANALYSIS (from rule-based systems):
- Word count: {word_count}
- Rule-based grammar score: {grammar_score}/100
- Structural errors detected: {structural_errors}
- Vocabulary score: {vocab_score}/100

YOUR TASK:
Evaluate the speech on these 5 dimensions using a 0-100 scale:

1. coherence_score (0-100): How logically connected are the ideas? Do topics flow naturally? Is there a clear message?

2. semantic_grammar_score (0-100): Beyond strict grammar rules, are sentences contextually appropriate? Would a native speaker find this natural even if technically imperfect?

3. clarity_score (0-100): How easy is this to understand? Is the message clear despite any errors?

4. argument_strength (0-100): How persuasive or well-reasoned is this? (Return 0 if the speech is not attempting to persuade or argue)

5. naturalness_score (0-100): Does this sound like authentic human speech? Is the phrasing conversational?

CRITICAL INSTRUCTIONS:
- Return ONLY the JSON structure below
- No markdown code blocks (no ```json)
- No explanatory text before or after
- All scores must be numbers between 0-100
- summary_feedback must be 2-3 sentences maximum

REQUIRED JSON FORMAT:
{{
  "coherence_score": <number>,
  "semantic_grammar_score": <number>,
  "clarity_score": <number>,
  "argument_strength": <number>,
  "naturalness_score": <number>,
  "summary_feedback": "<concise 2-3 sentence assessment>"
}}"""
        
        return prompt
    
    def _call_llm(self, prompt: str) -> str:
        """
        Call the LLM API based on provider
        """
        if self.provider == "openai":
            return self._call_openai_compatible(prompt)
        elif self.provider == "groq":
            return self._call_groq(prompt)
        elif self.provider == "anthropic":
            return self._call_anthropic(prompt)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def _call_openai_compatible(self, prompt: str) -> str:
        """
        Call OpenAI API
        """
        endpoint = self.endpoints[self.provider]
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a speech evaluation expert. Return only valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": self.temperature,
            "response_format": {"type": "json_object"}
        }
        
        response = requests.post(
            endpoint,
            headers=headers,
            json=payload,
            timeout=self.timeout
        )
        
        # Enhanced error handling for debugging
        if response.status_code != 200:
            try:
                error_detail = response.json()
                raise Exception(f"API Error {response.status_code}: {error_detail}")
            except:
                raise Exception(f"API Error {response.status_code}: {response.text[:200]}")
        
        response.raise_for_status()
        data = response.json()
        
        return data["choices"][0]["message"]["content"]
    
    def _call_groq(self, prompt: str) -> str:
        """
        Call Groq API using official Groq SDK with robust fallback logic
        """
        if not self.groq_client:
            raise Exception("Groq client not initialized")
        
        messages = [
            {
                "role": "system",
                "content": "You are a speech evaluation expert. Return only valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
        
        # Try primary model first
        try:
            print(f"🔄 Calling Groq API with primary model: {self.model}")
            response = self.groq_client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            llm_output = response.choices[0].message.content
            print(f"✓ Primary model {self.model} responded successfully")
            return llm_output
            
        except Exception as primary_error:
            # Log detailed error for primary model
            error_msg = str(primary_error)
            print(f"❌ Primary model {self.model} failed")
            print(f"   Error: {error_msg}")
            
            # Check if it's a model decommissioned error
            if "model_decommissioned" in error_msg.lower() or "400" in error_msg:
                print(f"   → Model appears to be decommissioned or unavailable")
            
            # Try fallback model if available
            if self.groq_fallback_model:
                try:
                    print(f"🔄 Attempting fallback model: {self.groq_fallback_model}")
                    response = self.groq_client.chat.completions.create(
                        model=self.groq_fallback_model,
                        messages=messages,
                        temperature=self.temperature,
                        max_tokens=self.max_tokens
                    )
                    
                    llm_output = response.choices[0].message.content
                    print(f"✓ Fallback model {self.groq_fallback_model} responded successfully")
                    return llm_output
                    
                except Exception as fallback_error:
                    # Log detailed error for fallback model
                    fallback_msg = str(fallback_error)
                    print(f"❌ Fallback model {self.groq_fallback_model} also failed")
                    print(f"   Error: {fallback_msg}")
                    print(f"⚠️  Both primary and fallback models failed - falling back to deterministic analysis")
                    raise Exception(f"Both Groq models failed. Primary: {error_msg[:100]}... Fallback: {fallback_msg[:100]}...")
            else:
                # No fallback model configured
                print(f"⚠️  No fallback model configured - falling back to deterministic analysis")
                raise Exception(f"Primary model failed and no fallback configured: {error_msg}")
    
    def _call_anthropic(self, prompt: str) -> str:
        """
        Call Anthropic Claude API
        """
        endpoint = self.endpoints["anthropic"]
        
        headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        }
        
        payload = {
            "model": self.model,
            "max_tokens": 1024,
            "temperature": self.temperature,
            "messages": [
                {
                    "role": "user",
                    "content": prompt + "\n\nReminder: Return ONLY valid JSON, nothing else."
                }
            ]
        }
        
        response = requests.post(
            endpoint,
            headers=headers,
            json=payload,
            timeout=self.timeout
        )
        
        response.raise_for_status()
        data = response.json()
        
        return data["content"][0]["text"]
    
    def _parse_response(self, response_text: str) -> Optional[Dict]:
        """
        Parse and validate LLM response
        """
        try:
            # Remove markdown code blocks if present
            response_text = response_text.strip()
            if response_text.startswith("```"):
                # Extract JSON from markdown
                lines = response_text.split("\n")
                response_text = "\n".join(lines[1:-1])  # Remove first and last line
            
            # Parse JSON
            data = json.loads(response_text)
            
            # Validate required fields
            required_fields = [
                "coherence_score",
                "semantic_grammar_score",
                "clarity_score",
                "argument_strength",
                "naturalness_score",
                "summary_feedback"
            ]
            
            for field in required_fields:
                if field not in data:
                    print(f"⚠️  Missing field: {field}")
                    return None
            
            # Validate score ranges (0-100)
            score_fields = [f for f in required_fields if f.endswith("_score")]
            for field in score_fields:
                score = data[field]
                if not isinstance(score, (int, float)) or score < 0 or score > 100:
                    print(f"⚠️  Invalid score for {field}: {score}")
                    return None
            
            # Validate feedback is string
            if not isinstance(data["summary_feedback"], str):
                print("⚠️  summary_feedback must be a string")
                return None
            
            return data
            
        except json.JSONDecodeError as e:
            print(f"⚠️  JSON parsing error: {e}")
            print(f"   Response text: {response_text[:200]}...")
            return None
        except Exception as e:
            print(f"⚠️  Validation error: {e}")
            return None
    
    def _get_fallback_response(self, reason: str) -> Dict:
        """
        Return fallback response when LLM is unavailable
        """
        return {
            "available": False,
            "reason": reason,
            "coherence_score": 0,
            "semantic_grammar_score": 0,
            "clarity_score": 0,
            "argument_strength": 0,
            "naturalness_score": 0,
            "summary_feedback": "LLM analysis unavailable. Using deterministic scoring only.",
            "response_time": 0,
            "provider": "none",
            "model": "none"
        }


# Convenience function for easy import
def analyze_with_llm(transcript: str, deterministic_metrics: Dict) -> Dict:
    """
    Analyze transcript using LLM
    
    Args:
        transcript: Speech transcript
        deterministic_metrics: Rule-based metrics from Layer 1
        
    Returns:
        LLM analysis results
    """
    analyzer = LLMAnalyzer()
    return analyzer.analyze(transcript, deterministic_metrics)
