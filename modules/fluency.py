"""
Fluency Analysis Module - Speech Type Aware
Adjusts fluency metrics based on speech context and type
"""

import spacy
from typing import Dict, List
import re


class FluencyAnalyzer:
    """
    Analyzes speech fluency with context awareness
    Adjusts expectations based on speech type (persuasive, informative, conversational)
    """
    
    def __init__(self, nlp=None):
        """Initialize with spaCy model"""
        self.nlp = nlp or spacy.load("en_core_web_sm")
        
        # WPM thresholds by speech type
        self.wpm_thresholds = {
            "persuasive": {"min": 90, "optimal_min": 100, "optimal_max": 140, "max": 160},
            "emotional": {"min": 90, "optimal_min": 100, "optimal_max": 140, "max": 160},
            "informative": {"min": 120, "optimal_min": 140, "optimal_max": 160, "max": 180},
            "conversational": {"min": 110, "optimal_min": 130, "optimal_max": 150, "max": 170},
            "default": {"min": 90, "optimal_min": 120, "optimal_max": 160, "max": 180}
        }
        
        # Filler words (but consider context)
        self.filler_words = {
            'um', 'uh', 'like', 'you know', 'sort of', 'kind of', 
            'basically', 'actually', 'literally', 'i mean'
        }
    
    def analyze_fluency(self, text: str, speech_type: str = "default", 
                       duration_seconds: float = None, 
                       pause_info: List[Dict] = None,
                       grammar_error_rate: float = 0.0) -> Dict:
        """
        Analyze speech fluency with context awareness
        ZERO-PROTECTION: All calculations safe
        
        Args:
            text: Transcript text
            speech_type: Type of speech (persuasive, informative, conversational)
            duration_seconds: Audio duration in seconds
            pause_info: List of pause information from transcription
            
        Returns:
            Dict with fluency metrics - no undefined values
        """
        # DEFENSIVE: handle empty input
        if not text or not isinstance(text, str):
            return self._return_empty_fluency()
        
        try:
            doc = self.nlp(text)
        except Exception:
            return self._return_empty_fluency()
        
        # Calculate WPM with ZERO-PROTECTION
        word_count = len([t for t in doc if not t.is_punct and t.text.strip()])
        wpm = self._calculate_wpm(word_count, duration_seconds) if duration_seconds and duration_seconds > 0 else None
        
        # Analyze filler words (context-aware)
        filler_analysis = self._analyze_fillers(doc)
        
        # Analyze pauses (if available)
        pause_analysis = self._analyze_pauses(pause_info) if pause_info else None
        
        # Analyze sentence flow
        flow_analysis = self._analyze_sentence_flow(doc)
        
        # Calculate fluency score based on speech type
        fluency_score = self._calculate_fluency_score(
            wpm, speech_type, filler_analysis, pause_analysis, flow_analysis, grammar_error_rate
        )
        
        return {
            "fluency_score": round(float(fluency_score), 1),
            "wpm": round(float(wpm), 1) if wpm else None,
            "wpm_assessment": self._assess_wpm(wpm, speech_type) if wpm else "unknown",
            "filler_word_analysis": filler_analysis,
            "pause_analysis": pause_analysis,
            "flow_analysis": flow_analysis,
            "speech_type_adjusted": True
        }
    
    def _return_empty_fluency(self) -> Dict:
        """Return safe empty result for fluency"""
        return {
            "fluency_score": 50.0,
            "wpm": None,
            "wpm_assessment": "unknown",
            "filler_word_analysis": {
                "filler_count": 0,
                "filler_rate": 0.0,
                "fillers": [],
                "assessment": "unknown"
            },
            "pause_analysis": None,
            "flow_analysis": {"assessment": "insufficient_data"},
            "speech_type_adjusted": False
        }
    
    def _calculate_wpm(self, word_count: int, duration_seconds: float) -> float:
        """
        Calculate words per minute - NO rounding until final output
        Formula: wpm = total_words / (duration_seconds / 60)
        """
        if duration_seconds <= 0:
            return 0.0
        
        # DO NOT round - keep precision for calculations
        minutes = duration_seconds / 60.0
        wpm = word_count / minutes if minutes > 0 else 0.0
        
        return wpm  # Return unrounded value
    
    def _assess_wpm(self, wpm: float, speech_type: str) -> str:
        """
        Assess WPM based on speech type with proper classification
        Rate classification:
            < 90 = slow
            90–160 = normal
            160–180 = fast
            > 180 = very_fast
        Only penalize extreme values.
        """
        thresholds = self.wpm_thresholds.get(speech_type, self.wpm_thresholds["default"])
        
        # General classification (baseline)
        if wpm < 90:
            assessment = "slow"
        elif wpm >= 90 and wpm <= 160:
            assessment = "normal"
        elif wpm > 160 and wpm <= 180:
            assessment = "fast"
        else:  # > 180
            assessment = "very_fast"
        
        # Adjust based on speech type optimal range
        if wpm >= thresholds["optimal_min"] and wpm <= thresholds["optimal_max"]:
            assessment = "optimal"
        
        return assessment
    
    def _analyze_fillers(self, doc) -> Dict:
        """
        Analyze filler words with context awareness
        Some uses of "like" or "actually" are legitimate
        """
        filler_instances = []
        total_words = len([t for t in doc if not t.is_punct])
        
        for token in doc:
            word = token.text.lower()
            
            # Check single-word fillers
            if word in self.filler_words:
                # Context check: is it used legitimately?
                is_legitimate = self._is_legitimate_use(token)
                
                if not is_legitimate:
                    filler_instances.append({
                        "word": token.text,
                        "position": token.i,
                        "is_filler": True
                    })
        
        # Check multi-word fillers
        text_lower = doc.text.lower()
        for filler in ['you know', 'i mean', 'sort of', 'kind of']:
            count = text_lower.count(filler)
            for _ in range(count):
                filler_instances.append({
                    "word": filler,
                    "position": -1,
                    "is_filler": True
                })
        
        filler_rate = len(filler_instances) / total_words if total_words > 0 else 0
        
        return {
            "filler_count": len(filler_instances),
            "filler_rate": filler_rate,
            "fillers": filler_instances,
            "assessment": self._assess_filler_rate(filler_rate)
        }
    
    def _is_legitimate_use(self, token) -> bool:
        """
        Check if a potential filler word is used legitimately
        Example: "I like it" (legitimate) vs "It was, like, amazing" (filler)
        """
        word = token.text.lower()
        
        # "like" can be a verb or preposition
        if word == "like":
            if token.pos_ in ["VERB", "ADP"]:
                return True
        
        # "actually" can be a legitimate adverb
        if word == "actually":
            # If it's modifying a verb or adjective, it's legitimate
            if token.head.pos_ in ["VERB", "ADJ"]:
                return True
        
        # "basically" is often legitimate if used once or twice
        if word == "basically":
            doc = token.doc
            count = sum(1 for t in doc if t.text.lower() == "basically")
            if count <= 2:
                return True
        
        return False
    
    def _assess_filler_rate(self, rate: float) -> str:
        """Assess filler word rate"""
        if rate < 0.02:
            return "excellent"
        elif rate < 0.05:
            return "good"
        elif rate < 0.08:
            return "acceptable"
        else:
            return "needs_improvement"
    
    def _analyze_pauses(self, pause_info: List[Dict]) -> Dict:
        """
        Analyze pause patterns
        Long pauses (>3s) may indicate issues, but strategic pauses are good
        """
        if not pause_info:
            return None
        
        long_pauses = [p for p in pause_info if p.get("duration", 0) > 3.0]
        strategic_pauses = [p for p in pause_info if 0.5 <= p.get("duration", 0) <= 2.0]
        
        return {
            "total_pauses": len(pause_info),
            "long_pauses": len(long_pauses),
            "strategic_pauses": len(strategic_pauses),
            "assessment": "good" if len(long_pauses) <= 2 else "needs_improvement"
        }
    
    def _analyze_sentence_flow(self, doc) -> Dict:
        """
        Analyze sentence structure and flow with ZERO-PROTECTION
        Good variety in sentence length is positive
        """
        sentences = list(doc.sents)
        
        if not sentences:
            return {"assessment": "insufficient_data"}
        
        # Calculate sentence lengths - ZERO-PROTECTION
        lengths = [len([t for t in sent if not t.is_punct and t.text.strip()]) for sent in sentences]
        
        # Filter out empty sentences
        lengths = [l for l in lengths if l > 0]
        
        if not lengths:
            return {"assessment": "insufficient_data"}
        
        # ZERO-PROTECTION: safe average calculation
        avg_length = float(sum(lengths) / len(lengths)) if len(lengths) > 0 else 0.0
        
        # Calculate variety (standard deviation) - ZERO-PROTECTION
        if len(lengths) > 1:
            variance = sum((x - avg_length) ** 2 for x in lengths) / len(lengths)
            std_dev = variance ** 0.5
        else:
            std_dev = 0.0
        
        # Good flow has variety but not too extreme
        has_variety = std_dev > 3 and std_dev < 15
        
        return {
            "sentence_count": int(len(sentences)),
            "avg_sentence_length": round(float(avg_length), 1),
            "length_variety": round(float(std_dev), 1),
            "has_good_variety": bool(has_variety),
            "assessment": "good" if has_variety else "acceptable"
        }
    
    def _calculate_fluency_score(self, wpm: float, speech_type: str, 
                                 filler_analysis: Dict, pause_analysis: Dict,
                                 flow_analysis: Dict, error_rate: float = 0.0) -> float:
        """
        Calculate overall fluency score with CALIBRATED FORMULA
        DO NOT automatically give 100 - use WPM-based assessment
        
        CALIBRATED RANGES:
        130-160 WPM → 90-100 (optimal)
        110-129 or 161-180 WPM → 75-89 (good)
        Below 110 or above 180 → reduce sharply (needs work)
        
        Then reduce 1-2 points per major grammar break that disrupts flow.
        """
        score = 50.0  # Start from middle, not 100
        
        # WPM-based scoring (PRIMARY COMPONENT - 60% influence)
        if wpm is not None and wpm > 0:
            if 130 <= wpm <= 160:
                # Optimal range: 90-100
                wpm_score = 90 + ((wpm - 130) / 30) * 10
            elif 110 <= wpm < 130:
                # Good but slow: 75-89
                wpm_score = 75 + ((wpm - 110) / 20) * 14
            elif 160 < wpm <= 180:
                # Good but fast: 75-89
                wpm_score = 89 - ((wpm - 160) / 20) * 14
            elif wpm < 110:
                # Too slow: reduce sharply
                wpm_score = max(40, 75 - (110 - wpm) * 1.5)
            else:  # wpm > 180
                # Too fast: reduce sharply
                wpm_score = max(40, 75 - (wpm - 180) * 1.5)
            
            score = wpm_score
        else:
            # No WPM data: default to 70
            score = 70.0
        
        # Filler words penalty (reduce 1-3 points per % filler rate)
        if filler_analysis and "filler_rate" in filler_analysis:
            filler_rate = float(filler_analysis["filler_rate"])
            filler_penalty = filler_rate * 200  # 5% filler = -10 points
            score -= filler_penalty
        
        # Pause penalty (long pauses disrupt fluency)
        if pause_analysis and pause_analysis.get("assessment") == "needs_improvement":
            score -= 5
        
        # Flow penalty (poor sentence variety)
        if flow_analysis and flow_analysis.get("assessment") != "good":
            score -= 3
        
        # FLUENCY INFLATION FIX: Apply error-rate-based penalties
        # If grammar quality is poor, fluency score should reflect that
        if error_rate >= 0.08:
            score -= 12  # High error rate: significant fluency reduction
        elif error_rate >= 0.05:
            score -= 8   # Moderate error rate: moderate fluency reduction
        
        return max(0.0, min(100.0, round(float(score), 1)))
