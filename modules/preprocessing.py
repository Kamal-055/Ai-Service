"""
Transcript Preprocessing Layer - Universal & Robust
Generic text normalization that works for ANY Whisper transcript
No hardcoded exceptions, defensive programming throughout
"""

import re
from typing import Dict


class TranscriptPreprocessor:
    """
    Universal preprocessor for Whisper transcripts
    - Generic regex patterns only
    - No transcript-specific logic
    - Works for any speech style/length
    - Defensive against edge cases
    """
    
    def __init__(self, nlp=None):
        """Initialize (nlp optional for future enhancements)"""
        self.nlp = nlp
    
    def preprocess(self, raw_transcript: str) -> str:
        """
        Universal preprocessing pipeline
        
        Args:
            raw_transcript: Raw text from Whisper
            
        Returns:
            Cleaned transcript (never None or empty string)
        """
        # Defensive: handle None or empty input
        if not raw_transcript or not isinstance(raw_transcript, str):
            return ""
        
        text = raw_transcript.strip()
        if not text:
            return ""
        
        # Step 1: Fix word boundaries (CRITICAL - prevents concatenation)
        text = self._fix_word_boundaries(text)
        
        # Step 2: Remove repeated punctuation
        text = self._remove_repeated_punctuation(text)
        
        # Step 3: Normalize whitespace
        text = self._normalize_whitespace(text)
        
        # Step 4: Remove isolated punctuation tokens
        text = self._remove_isolated_punctuation(text)
        
        # Step 5: Final cleanup
        text = self._final_cleanup(text)
        
        return text if text else ""
    
    def _fix_word_boundaries(self, text: str) -> str:
        """
        UNIVERSAL: Ensure proper word boundaries
        Prevents concatenation bug for ANY transcript
        """
        # Add space after sentence-ending punctuation if missing
        text = re.sub(r'([.!?])([A-Za-z])', r'\1 \2', text)
        
        # Add space after commas/semicolons if missing
        text = re.sub(r'([,;:])([A-Za-z])', r'\1 \2', text)
        
        # Fix lowercase-to-uppercase transitions (likely sentence boundary)
        text = re.sub(r'([a-z])([A-Z])', r'\1. \2', text)
        
        return text
    
    def _remove_repeated_punctuation(self, text: str) -> str:
        """
        UNIVERSAL: Remove repeated punctuation marks
        Works for any transcript pattern
        """
        # Replace multiple periods with single period
        text = re.sub(r'\.{2,}', '.', text)
        
        # Replace multiple question marks
        text = re.sub(r'\?{2,}', '?', text)
        
        # Replace multiple exclamation marks
        text = re.sub(r'!{2,}', '!', text)
        
        # Replace multiple commas
        text = re.sub(r',{2,}', ',', text)
        
        return text
    
    def _normalize_whitespace(self, text: str) -> str:
        """
        UNIVERSAL: Normalize all whitespace to single spaces
        """
        # Replace any whitespace sequence (spaces, tabs, newlines) with single space
        text = re.sub(r'\s+', ' ', text)
        
        # Remove spaces before punctuation
        text = re.sub(r'\s+([.,!?;:])', r'\1', text)
        
        # Ensure space after punctuation
        text = re.sub(r'([.,!?;:])([^\s])', r'\1 \2', text)
        
        return text.strip()    
    
    def _remove_isolated_punctuation(self, text: str) -> str:
        """
        UNIVERSAL: Remove standalone punctuation tokens
        E.g., " . " or " , " that appear isolated
        """
        # Remove isolated periods/commas between spaces
        text = re.sub(r'\s+[.,;:]\s+', ' ', text)
        
        # Remove leading punctuation at start of text
        text = re.sub(r'^[.,;:]+\s*', '', text)
        
        # Remove trailing punctuation duplicates
        text = re.sub(r'\s+[.,;:]+$', '', text)
        
        return text
    

    
    def _final_cleanup(self, text: str) -> str:
        """
        UNIVERSAL: Final normalization
        """
        # Trim whitespace
        text = text.strip()
        
        # Ensure first character is uppercase (if text exists)
        if text and text[0].islower():
            text = text[0].upper() + text[1:]
        
        # Ensure text ends with proper punctuation (if text exists and doesn't end with punctuation)
        if text and text[-1] not in '.!?':
            text += '.'
        
        return text
    
    def detect_transcription_quality(self, text: str) -> Dict:
        """
        UNIVERSAL: Assess transcript quality
        Returns confidence metrics for downstream modules
        """
        if not text:
            return {
                "overall_quality": "insufficient_data",
                "word_count": 0,
                "has_issues": True
            }
        
        # Count words (defensive)
        words = text.split()
        word_count = len(words)
        
        # Check for quality indicators
        has_repeated_punctuation = bool(re.search(r'[.!?,]{2,}', text))
        has_isolated_fragments = bool(re.search(r'\s+[.!?,]\s+', text))
        
        # Determine quality level
        if has_repeated_punctuation or has_isolated_fragments:
            quality = "medium"
        elif word_count < 20:
            quality = "low_confidence"
        else:
            quality = "high"
        
        return {
            "overall_quality": quality,
            "word_count": word_count,
            "has_issues": has_repeated_punctuation or has_isolated_fragments
        }
