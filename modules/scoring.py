"""
Hybrid Scoring System v3.0
Orchestrates 3-layer architecture: Deterministic + LLM + Fusion
Combines rule-based and semantic analysis for accurate, explainable speech evaluation
"""

from modules.llm_analysis import LLMAnalyzer
from modules.fusion_engine import FusionEngine
from modules.report_generator import ReportGenerator


class HybridScoringSystem:
    """
    Hybrid scoring system that orchestrates the 3-layer architecture
    """
    
    def __init__(self):
        """Initialize hybrid scoring system"""
        self.llm_analyzer = LLMAnalyzer()
        self.fusion_engine = FusionEngine()
        self.report_generator = ReportGenerator()
    
    def analyze_speech(
        self,
        transcript: str,
        grammar_results: dict,
        vocabulary_results: dict,
        fluency_results: dict,
        rhetoric_results: dict,
        speech_type: str = "general",
        metadata: dict = None
    ) -> dict:
        """
        Complete speech analysis using hybrid architecture
        
        Args:
            transcript: The speech transcript
            grammar_results: Results from grammar analysis
            vocabulary_results: Results from vocabulary analysis
            fluency_results: Results from fluency analysis
            rhetoric_results: Results from rhetorical analysis
            speech_type: Type of speech (persuasive, informative, etc.)
            metadata: Additional metadata (word count, duration, etc.)
            
        Returns:
            Comprehensive evaluation report
        """
        # === LAYER 1: DETERMINISTIC ANALYSIS ===
        deterministic_metrics = self._compile_deterministic_metrics(
            grammar_results,
            vocabulary_results,
            fluency_results,
            rhetoric_results
        )
        
        # === LAYER 2: LLM SEMANTIC ANALYSIS ===
        llm_results = self.llm_analyzer.analyze(transcript, deterministic_metrics)
        
        # === LAYER 3: FUSION SCORING ===
        fused_results = self.fusion_engine.fuse_scores(
            deterministic_metrics,
            llm_results
        )
        
        # === GENERATE FINAL REPORT ===
        final_metadata = metadata or {}
        final_metadata["speech_type"] = speech_type
        
        report = self.report_generator.generate_report(
            fused_results,
            deterministic_metrics,
            llm_results,
            final_metadata
        )
        
        return report
    
    def _compile_deterministic_metrics(
        self,
        grammar_results: dict,
        vocabulary_results: dict,
        fluency_results: dict,
        rhetoric_results: dict
    ) -> dict:
        """
        Compile all deterministic metrics into single dictionary
        
        CALIBRATION: Apply vocabulary capping if grammar error rate > 5%
        """
        # Calculate clarity score from structural metrics
        clarity_score = self._calculate_clarity_score(grammar_results)
        
        # Calculate rhetorical score
        rhetorical_score = self._calculate_rhetorical_score(rhetoric_results)
        
        # Calculate confidence score from filler frequency
        confidence_score = self._calculate_confidence_score(fluency_results)
        
        # Get vocabulary score
        vocab_score = vocabulary_results.get("vocabulary_score", 0)
        
        # VOCABULARY CAPPING: Cap at 85 if grammar error rate > 5%
        error_count = len(grammar_results.get("real_grammar_errors", []))
        word_count = grammar_results.get("word_count", 100)
        error_rate = error_count / max(word_count, 1)
        
        if error_rate > 0.05 and vocab_score > 85:
            vocab_score = 85.0  # Cap vocabulary score
        
        return {
            # Grammar metrics
            "grammar_score": grammar_results.get("grammar_score", 0),
            "structural_error_count": grammar_results.get("structural_errors", 0),
            "verb_construction_errors": grammar_results.get("verb_construction_errors", 0),
            "error_count": error_count,
            "error_rate": error_rate,
            
            # Vocabulary metrics (with capping applied)
            "vocabulary_score": vocab_score,
            "lexical_diversity": vocabulary_results.get("lexical_diversity", 0),
            "unique_word_count": vocabulary_results.get("unique_word_count", 0),
            
            # Fluency metrics
            "fluency_score": fluency_results.get("fluency_score", 0),
            "wpm": fluency_results.get("wpm", 0),
            "filler_count": fluency_results.get("filler_count", 0),
            "filler_rate": fluency_results.get("filler_frequency", 0),
            
            # Clarity (calculated)
            "clarity_score": clarity_score,
            
            # Rhetorical patterns
            "rhetorical_patterns": rhetoric_results.get("rhetorical_devices", {}),
            "rhetorical_score": rhetorical_score,
            
            # Confidence (calculated)
            "confidence_score": confidence_score,
            
            # Word count
            "word_count": fluency_results.get("word_count", 0)
        }
    
    def _calculate_clarity_score(self, grammar_results: dict) -> float:
        """
        Calculate clarity score based on structural integrity
        Higher structural error count = lower clarity
        """
        structural_errors = grammar_results.get("structural_errors", 0)
        word_count = grammar_results.get("word_count", 100)
        
        # Calculate error rate per 100 words
        if word_count > 0:
            error_rate = (structural_errors / word_count) * 100
        else:
            error_rate = 0
        
        # Convert to score (0-100)
        if error_rate == 0:
            return 100.0
        elif error_rate < 2:
            return 95.0 - (error_rate * 2.5)
        elif error_rate < 5:
            return 85.0 - ((error_rate - 2) * 5)
        elif error_rate < 10:
            return 70.0 - ((error_rate - 5) * 4)
        elif error_rate < 15:
            return 50.0 - ((error_rate - 10) * 3)
        else:
            return max(0.0, 35.0 - ((error_rate - 15) * 2))
    
    def _calculate_rhetorical_score(self, rhetoric_results: dict) -> float:
        """
        Calculate rhetorical effectiveness score based on device usage
        """
        devices = rhetoric_results.get("rhetorical_devices", {})
        
        if not devices:
            return 50.0  # Neutral score if no devices detected
        
        # Count total devices
        total_devices = sum(len(instances) if isinstance(instances, list) else 0 
                          for instances in devices.values())
        
        # Score based on device count (0-100)
        if total_devices == 0:
            return 50.0
        elif total_devices <= 2:
            return 60.0 + (total_devices * 5)
        elif total_devices <= 5:
            return 70.0 + ((total_devices - 2) * 5)
        elif total_devices <= 8:
            return 85.0 + ((total_devices - 5) * 3)
        else:
            return min(100.0, 94.0 + ((total_devices - 8) * 1))
    
    def _calculate_confidence_score(self, fluency_results: dict) -> float:
        """
        Calculate confidence score based on filler word frequency
        """
        filler_frequency = fluency_results.get("filler_frequency", 0)
        
        # Lower filler frequency = higher confidence score
        if filler_frequency == 0:
            return 100.0
        elif filler_frequency < 1:
            return 95.0 + (1 - filler_frequency) * 5
        elif filler_frequency < 2:
            return 85.0 + (2 - filler_frequency) * 10
        elif filler_frequency < 3:
            return 70.0 + (3 - filler_frequency) * 15
        elif filler_frequency < 5:
            return 50.0 + (5 - filler_frequency) * 10
        elif filler_frequency < 8:
            return 30.0 + (8 - filler_frequency) * 6.67
        else:
            return max(0.0, 30.0 - ((filler_frequency - 8) * 3))


# Legacy scoring system (kept for backwards compatibility)
class ScoringSystem:
    def __init__(self):
        """Initialize scoring system with rebalanced weights"""
        # Updated weights as specified
        self.weights = {
            "grammar": 0.25,      # 25%
            "fluency": 0.20,      # 20%
            "vocabulary": 0.20,   # 20%
            "clarity": 0.20,      # 20%
            "confidence": 0.15    # 15%
        }
        
        # Rhetorical device bonuses (max 5% of total score = 5 points)
        self.rhetorical_bonuses = {
            "anaphora": 2,
            "epistrophe": 2,
            "parallelism": 1,
            "tricolon": 1,
            "rhetorical_questions": 0.5
        }
        
        # Ideal ranges for metrics
        self.ideal_ranges = {
            "words_per_minute": (120, 160),
            "sentence_length": (10, 18),
            "lexical_diversity": 60,  # minimum
            "complexity": (40, 70)
        }
    
    def calculate_score(self, metrics, speech_type="general", rhetorical_devices=None):
        """
        Calculate overall score based on metrics with rhetorical bonuses
        
        Args:
            metrics: Dictionary of calculated metrics
            speech_type: Type of speech
            rhetorical_devices: Dict of detected rhetorical devices
            
        Returns:
            Dictionary with overall score and breakdown
        """
        # Use equal weights (no adjustment by speech type)
        weights = self.weights.copy()
        
        # Calculate individual component scores
        grammar_score = metrics.get("grammar_score", 
                                    self._calculate_grammar_score(metrics))
        fluency_score = metrics.get("fluency_score", 
                                   self._calculate_fluency_score(metrics))
        vocabulary_score = metrics.get("vocabulary_score", 
                                      self._calculate_vocabulary_score(metrics))
        clarity_score = metrics.get("clarity_score", 
                                   self._calculate_clarity_score(metrics))
        confidence_score = metrics.get("confidence_score", 
                                      self._calculate_confidence_score(metrics))
        
        # Calculate weighted overall score
        base_score = (
            grammar_score * weights["grammar"] +
            fluency_score * weights["fluency"] +
            vocabulary_score * weights["vocabulary"] +
            clarity_score * weights["clarity"] +
            confidence_score * weights["confidence"]
        )
        
        # Add rhetorical bonuses
        rhetorical_bonus = 0
        if rhetorical_devices:
            rhetorical_bonus = self._calculate_rhetorical_bonus(rhetorical_devices)
        
        # Final score with bonuses (capped at 100)
        overall_score = min(100, base_score + rhetorical_bonus)
        
        # Round to 1 decimal place
        overall_score = round(overall_score, 1)
        
        return {
            "overall_score": overall_score,
            "grade": self._get_grade(overall_score),
            "rhetorical_bonus": round(rhetorical_bonus, 1),
            "breakdown": {
                "grammar": {
                    "score": round(grammar_score, 1),
                    "weight": weights["grammar"] * 100,
                    "contribution": round(grammar_score * weights["grammar"], 1)
                },
                "fluency": {
                    "score": round(fluency_score, 1),
                    "weight": weights["fluency"] * 100,
                    "contribution": round(fluency_score * weights["fluency"], 1)
                },
                "vocabulary": {
                    "score": round(vocabulary_score, 1),
                    "weight": weights["vocabulary"] * 100,
                    "contribution": round(vocabulary_score * weights["vocabulary"], 1)
                },
                "clarity": {
                    "score": round(clarity_score, 1),
                    "weight": weights["clarity"] * 100,
                    "contribution": round(clarity_score * weights["clarity"], 1)
                },
                "confidence": {
                    "score": round(confidence_score, 1),
                    "weight": weights["confidence"] * 100,
                    "contribution": round(confidence_score * weights["confidence"], 1)
                }
            }
        }
    
    def _calculate_rhetorical_bonus(self, rhetorical_devices):
        """
        Calculate bonus points for rhetorical devices
        Rewards persuasive structure without penalizing for repetition
        Max 5% of total score = 5 points
        """
        bonus = 0
        
        devices = rhetorical_devices.get("rhetorical_devices", {})
        
        for device_type, instances in devices.items():
            if isinstance(instances, list) and instances:
                count = len(instances)
                device_bonus = self.rhetorical_bonuses.get(device_type, 0)
                bonus += count * device_bonus
        
        # Cap bonus at 5 points (5% of 100)
        return min(5.0, bonus)
    
    def _calculate_grammar_score(self, metrics):
        """Calculate grammar score (0-100) with ZERO-PROTECTION"""
        # Based on grammar accuracy (100 - error_rate)
        # DEFENSIVE: ensure valid numeric value
        if not metrics or not isinstance(metrics, dict):
            return 50.0
        
        grammar_accuracy = metrics.get("grammar_accuracy", 0)
        
        # Ensure valid percentage
        grammar_accuracy = max(0.0, min(100.0, float(grammar_accuracy)))
        
        # Direct mapping with slight boost for perfect grammar
        if grammar_accuracy >= 98:
            return 100.0
        elif grammar_accuracy >= 95:
            return 90.0 + (grammar_accuracy - 95) * 2
        elif grammar_accuracy >= 85:
            return 75.0 + (grammar_accuracy - 85) * 1.5
        elif grammar_accuracy >= 70:
            return 50.0 + (grammar_accuracy - 70) * 1.67
        else:
            return max(0.0, grammar_accuracy * 0.7)
    
    def _calculate_fluency_score(self, metrics):
        """Calculate fluency score (0-100) with ZERO-PROTECTION"""
        # DEFENSIVE: ensure valid input
        if not metrics or not isinstance(metrics, dict):
            return 50.0
        
        wpm = float(metrics.get("words_per_minute", 0))
        continuity = float(metrics.get("sentence_continuity_score", 0))
        
        # ZERO-PROTECTION: ensure non-negative values
        wpm = max(0.0, wpm)
        continuity = max(0.0, continuity)
        
        # Words per minute score (ideal range: 120-160)
        if wpm == 0:
            wpm_score = 50.0  # No timing data
        elif wpm < 80:
            wpm_score = max(0.0, wpm * 0.5)  # Too slow
        elif wpm < 120:
            wpm_score = 40.0 + (wpm - 80) * 1.25  # Slightly slow
        elif wpm <= 160:
            wpm_score = 90.0 + (160 - abs(140 - wpm)) * 0.5  # Ideal range
        elif wpm <= 200:
            wpm_score = 70.0 + (200 - wpm) * 0.5  # Slightly fast
        else:
            wpm_score = max(30.0, 100.0 - (wpm - 200) * 0.5)  # Too fast
        
        # Continuity score (higher is better, up to a point)
        if continuity < 10:
            continuity_score = 50.0  # Very choppy
        elif continuity < 20:
            continuity_score = 60.0 + continuity * 2
        elif continuity <= 40:
            continuity_score = 80.0 + (continuity - 20) * 1
        else:
            continuity_score = 100.0  # Good flow
        
        # Weighted combination (70% WPM, 30% continuity)
        fluency_score = float(wpm_score * 0.7 + continuity_score * 0.3)
        
        return min(100.0, max(0.0, fluency_score))
    
    def _calculate_vocabulary_score(self, metrics):
        """Calculate vocabulary score (0-100) with ZERO-PROTECTION"""
        # DEFENSIVE: ensure valid input
        if not metrics or not isinstance(metrics, dict):
            return 50.0
        
        lexical_diversity = float(metrics.get("lexical_diversity", 0))
        advanced_ratio = float(metrics.get("advanced_vocab_ratio", 0))
        repetition_score = float(metrics.get("repetition_score", 0))
        
        # ZERO-PROTECTION: ensure valid ranges
        lexical_diversity = max(0.0, min(100.0, lexical_diversity))
        advanced_ratio = max(0.0, min(100.0, advanced_ratio))
        repetition_score = max(0.0, repetition_score)
        
        # Lexical diversity score (target: 60+)
        if lexical_diversity >= 70:
            diversity_score = 100.0
        elif lexical_diversity >= 60:
            diversity_score = 85.0 + (lexical_diversity - 60) * 1.5
        elif lexical_diversity >= 50:
            diversity_score = 70.0 + (lexical_diversity - 50) * 1.5
        elif lexical_diversity >= 30:
            diversity_score = 40.0 + (lexical_diversity - 30) * 1.5
        else:
            diversity_score = lexical_diversity * 1.33
        
        # Advanced vocabulary bonus (0-15 points)
        advanced_bonus = min(15.0, advanced_ratio * 3)
        
        # Repetition penalty (0-20 points)
        if repetition_score > 30:
            repetition_penalty = 20.0
        elif repetition_score > 20:
            repetition_penalty = 10.0 + (repetition_score - 20) * 1
        elif repetition_score > 10:
            repetition_penalty = (repetition_score - 10) * 1
        else:
            repetition_penalty = 0.0
        
        vocab_score = float(diversity_score + advanced_bonus - repetition_penalty)
        
        return min(100.0, max(0.0, vocab_score))
    
    def _calculate_clarity_score(self, metrics):
        """Calculate clarity score (0-100) with ZERO-PROTECTION"""
        # DEFENSIVE: ensure valid input
        if not metrics or not isinstance(metrics, dict):
            return 50.0
        
        avg_sentence_length = float(metrics.get("avg_sentence_length", 0))
        complexity_score = float(metrics.get("sentence_complexity_score", 0))
        
        # ZERO-PROTECTION: ensure non-negative values
        avg_sentence_length = max(0.0, avg_sentence_length)
        complexity_score = max(0.0, min(100.0, complexity_score))
        
        # Sentence length score (ideal: 10-18 words)
        if 10 <= avg_sentence_length <= 18:
            length_score = 100.0
        elif 8 <= avg_sentence_length < 10 or 18 < avg_sentence_length <= 22:
            length_score = 85.0 + (10 - abs(avg_sentence_length - 14)) * 3
        elif 5 <= avg_sentence_length < 8 or 22 < avg_sentence_length <= 25:
            length_score = 60.0 + (15 - abs(avg_sentence_length - 14)) * 2
        else:
            length_score = max(30.0, 80.0 - abs(avg_sentence_length - 14) * 5)
        
        # Complexity score (ideal: 40-70)
        if 40 <= complexity_score <= 70:
            complex_score = 100.0
        elif 30 <= complexity_score < 40 or 70 < complexity_score <= 80:
            complex_score = 80.0 + (20 - abs(complexity_score - 55))
        else:
            complex_score = max(50.0, 100.0 - abs(complexity_score - 55))
        
        # Combined clarity score
        clarity = float(length_score * 0.6 + complex_score * 0.4)
        
        return min(100.0, max(0.0, clarity))
    
    def _calculate_confidence_score(self, metrics):
        """Calculate confidence score based on filler word frequency (0-100) with ZERO-PROTECTION"""
        # DEFENSIVE: ensure valid input
        if not metrics or not isinstance(metrics, dict):
            return 50.0
        
        filler_frequency = float(metrics.get("filler_frequency", 0))
        
        # ZERO-PROTECTION: ensure non-negative
        filler_frequency = max(0.0, filler_frequency)
        
        # Lower filler frequency = higher confidence score
        if filler_frequency == 0:
            return 100.0
        elif filler_frequency < 1:
            return 95.0 + (1 - filler_frequency) * 5
        elif filler_frequency < 2:
            return 85.0 + (2 - filler_frequency) * 10
        elif filler_frequency < 3:
            return 70.0 + (3 - filler_frequency) * 15
        elif filler_frequency < 5:
            return 50.0 + (5 - filler_frequency) * 10
        elif filler_frequency < 8:
            return 30.0 + (8 - filler_frequency) * 6.67
        elif filler_frequency < 12:
            return 10.0 + (12 - filler_frequency) * 5
        else:
            return max(0.0, 10.0 - (filler_frequency - 12) * 2)
    
    def _get_grade(self, score):
        """
        Convert numerical score to letter grade
        Grade mapping:
            A+ 95–100
            A 90–94
            A- 85–89
            B 80–84
            C 70–79
            D 60–69
            F < 60
        """
        if score >= 95:
            return "A+"
        elif score >= 90:
            return "A"
        elif score >= 85:
            return "A-"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
