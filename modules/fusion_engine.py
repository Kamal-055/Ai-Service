"""
Fusion Scoring Engine (Layer 3)
Intelligently combines deterministic (Layer 1) and LLM (Layer 2) scores
Applies anti-double-penalization logic and domain-specific weighting
"""

from typing import Dict, Tuple
from config import (
    FUSION_WEIGHTS,
    FUSION_WEIGHTS_FALLBACK,
    DOMAIN_WEIGHTS,
    GRADE_THRESHOLDS
)


class FusionEngine:
    """
    Combines deterministic and LLM scores using intelligent fusion logic
    """
    
    def __init__(self):
        """Initialize fusion engine"""
        self.fusion_weights = FUSION_WEIGHTS
        self.fallback_weights = FUSION_WEIGHTS_FALLBACK
        self.domain_weights = DOMAIN_WEIGHTS
        self.grade_thresholds = GRADE_THRESHOLDS
    
    def fuse_scores(self, deterministic: Dict, llm: Dict) -> Dict:
        """
        Fuse deterministic and LLM scores into final domain scores
        
        Args:
            deterministic: Scores from Layer 1 (rule-based)
            llm: Scores from Layer 2 (LLM analysis)
            
        Returns:
            Dictionary with fused scores and overall evaluation
        """
        llm_available = llm.get("available", False)
        
        # Select appropriate fusion weights
        weights = self.fusion_weights if llm_available else self.fallback_weights
        
        # Apply anti-double-penalization adjustments
        adjusted_weights = self._adjust_weights_for_context(
            weights, deterministic, llm, llm_available
        )
        
        # Calculate fused scores for each domain
        fused_scores = self._calculate_fused_scores(
            deterministic, llm, adjusted_weights, llm_available
        )
        
        # Calculate overall score
        overall_score = self._calculate_overall_score(fused_scores)
        
        # Determine grade
        grade = self._calculate_grade(overall_score)
        
        # Generate breakdown
        breakdown = self._generate_breakdown(
            fused_scores, deterministic, llm, llm_available
        )
        
        return {
            "overall_score": round(overall_score, 2),
            "grade": grade,
            "fused_scores": fused_scores,
            "breakdown": breakdown,
            "llm_available": llm_available,
            "weights_used": "hybrid" if llm_available else "deterministic_only"
        }
    
    def _adjust_weights_for_context(
        self,
        base_weights: Dict,
        deterministic: Dict,
        llm: Dict,
        llm_available: bool
    ) -> Dict:
        """
        Adjust fusion weights based on context to avoid double penalization
        
        Anti-double-penalization rules:
        1. If deterministic grammar is very low (<30), reduce LLM grammar weight
        2. If LLM detects coherence issues but structure is valid, it's stylistic
        3. If deterministic finds major structural issues, LLM should complement not duplicate
        """
        adjusted = {}
        
        for domain, weights in base_weights.items():
            adjusted[domain] = weights.copy()
        
        if not llm_available:
            return adjusted
        
        # Rule 1: If rule-based grammar collapsed, reduce LLM grammar weight
        grammar_score = deterministic.get("grammar_score", 100)
        if grammar_score < 30:
            # Severe grammar collapse - deterministic is more reliable
            adjusted["grammar"]["deterministic"] = 0.80
            adjusted["grammar"]["llm"] = 0.20
        
        # Rule 2: If structural errors are high but LLM coherence is good,
        # trust LLM more (might be rhetorical fragments)
        structural_errors = deterministic.get("structural_error_count", 0)
        coherence = llm.get("coherence_score", 50)
        
        if structural_errors > 5 and coherence > 70:
            # Structure flagged issues but LLM sees coherence - likely rhetorical
            adjusted["clarity"]["deterministic"] = 0.25
            adjusted["clarity"]["llm"] = 0.75
        
        # Rule 3: If vocabulary score is artificially high from malformed tokens,
        # trust LLM more
        vocab_score = deterministic.get("vocabulary_score", 0)
        lexical_diversity = deterministic.get("lexical_diversity", 0)
        
        if vocab_score > 80 and lexical_diversity < 40:
            # High vocab score but low diversity = likely inflated
            adjusted["vocabulary"]["deterministic"] = 0.60
            adjusted["vocabulary"]["llm"] = 0.40
        
        return adjusted
    
    def _calculate_fused_scores(
        self,
        deterministic: Dict,
        llm: Dict,
        weights: Dict,
        llm_available: bool
    ) -> Dict:
        """
        Calculate fused scores for all domains
        """
        fused = {}
        
        # Grammar: rule-based + semantic
        det_grammar = deterministic.get("grammar_score", 0)
        llm_grammar = llm.get("semantic_grammar_score", 0) if llm_available else 0
        fused["grammar"] = self._fuse_score(
            det_grammar, llm_grammar, weights["grammar"]
        )
        
        # Vocabulary: frequency + sophistication
        det_vocab = deterministic.get("vocabulary_score", 0)
        # LLM doesn't directly score vocabulary, use semantic grammar as proxy
        llm_vocab = llm.get("semantic_grammar_score", 0) if llm_available else 0
        fused["vocabulary"] = self._fuse_score(
            det_vocab, llm_vocab, weights["vocabulary"]
        )
        
        # Clarity: structural + semantic coherence
        det_clarity = deterministic.get("clarity_score", 0)
        llm_clarity = llm.get("coherence_score", 0) if llm_available else 0
        fused["clarity"] = self._fuse_score(
            det_clarity, llm_clarity, weights["clarity"]
        )
        
        # Fluency: WPM/fillers + naturalness
        det_fluency = deterministic.get("fluency_score", 0)
        llm_fluency = llm.get("naturalness_score", 0) if llm_available else 0
        fused["fluency"] = self._fuse_score(
            det_fluency, llm_fluency, weights["fluency"]
        )
        
        # Persuasiveness: rhetorical devices + argument strength
        det_persuasion = deterministic.get("rhetorical_score", 0)
        llm_persuasion = llm.get("argument_strength", 0) if llm_available else 0
        fused["persuasiveness"] = self._fuse_score(
            det_persuasion, llm_persuasion, weights["persuasiveness"]
        )
        
        # Confidence: filler-based only (no LLM component yet)
        fused["confidence"] = deterministic.get("confidence_score", 0)
        
        return fused
    
    def _fuse_score(
        self,
        det_score: float,
        llm_score: float,
        weights: Dict
    ) -> float:
        """
        Fuse two scores using weighted average
        """
        w_det = weights.get("deterministic", 1.0)
        w_llm = weights.get("llm", 0.0)
        
        fused = (w_det * det_score) + (w_llm * llm_score)
        
        # Ensure score is within 0-100
        return max(0.0, min(100.0, fused))
    
    def _calculate_overall_score(self, fused_scores: Dict) -> float:
        """
        Calculate overall score from fused domain scores using CALIBRATED weights
        
        Formula:
        final_score = (grammar * 0.30) + (fluency * 0.20) + (vocabulary * 0.20) +
                      (clarity * 0.15) + (confidence * 0.15)
        
        Returns:
            Float score rounded to 1 decimal place
        """
        overall = 0.0
        
        for domain, weight in self.domain_weights.items():
            domain_score = fused_scores.get(domain, 0)
            contribution = weight * domain_score
            overall += contribution
        
        # Round to 1 decimal place
        return round(max(0.0, min(100.0, overall)), 1)
    
    def _calculate_grade(self, score: float) -> str:
        """
        Convert numeric score to letter grade
        """
        for grade, threshold in self.grade_thresholds.items():
            if score >= threshold:
                return grade
        return "F"
    
    def _generate_breakdown(
        self,
        fused_scores: Dict,
        deterministic: Dict,
        llm: Dict,
        llm_available: bool
    ) -> Dict:
        """
        Generate detailed breakdown of strengths, weaknesses, and fusion logic
        """
        # Identify strengths (scores >= 80)
        strengths = []
        weaknesses = []
        
        for domain, score in fused_scores.items():
            if score >= 80:
                strengths.append(self._format_strength(domain, score))
            elif score < 60:
                weaknesses.append(self._format_weakness(domain, score))
        
        # Default messages if none found
        if not strengths:
            if fused_scores.get("grammar", 0) >= 70:
                strengths.append("Acceptable grammar")
            if fused_scores.get("fluency", 0) >= 70:
                strengths.append("Reasonable fluency")
        
        if not weaknesses:
            weaknesses.append("Minor improvements possible")
        
        # Generate fusion explanation
        fusion_explanation = self._generate_fusion_explanation(
            fused_scores, deterministic, llm, llm_available
        )
        
        return {
            "strengths": strengths,
            "weaknesses": weaknesses,
            "fusion_notes": fusion_explanation
        }
    
    def _format_strength(self, domain: str, score: float) -> str:
        """Format strength message"""
        domain_names = {
            "grammar": "Grammar accuracy",
            "vocabulary": "Vocabulary sophistication",
            "clarity": "Message clarity",
            "fluency": "Speech fluency",
            "persuasiveness": "Persuasive effectiveness",
            "confidence": "Confident delivery"
        }
        return f"{domain_names.get(domain, domain.title())} ({score:.1f}/100)"
    
    def _format_weakness(self, domain: str, score: float) -> str:
        """Format weakness message"""
        domain_names = {
            "grammar": "Grammar needs improvement",
            "vocabulary": "Vocabulary could be more sophisticated",
            "clarity": "Message clarity could improve",
            "fluency": "Fluency needs work",
            "persuasiveness": "Argument could be stronger",
            "confidence": "Reduce fillers for more confidence"
        }
        return f"{domain_names.get(domain, domain.title())} ({score:.1f}/100)"
    
    def _generate_fusion_explanation(
        self,
        fused_scores: Dict,
        deterministic: Dict,
        llm: Dict,
        llm_available: bool
    ) -> str:
        """
        Explain how scores were fused
        """
        if not llm_available:
            return "LLM analysis unavailable. Using deterministic scoring only."
        
        # Compare deterministic vs LLM for key domains
        grammar_det = deterministic.get("grammar_score", 0)
        grammar_llm = llm.get("semantic_grammar_score", 0)
        grammar_fused = fused_scores.get("grammar", 0)
        
        clarity_det = deterministic.get("clarity_score", 0)
        clarity_llm = llm.get("coherence_score", 0)
        clarity_fused = fused_scores.get("clarity", 0)
        
        notes = []
        
        # Grammar fusion note
        if abs(grammar_det - grammar_llm) > 15:
            if grammar_det < grammar_llm:
                notes.append(f"Grammar: Rule-based detected issues ({grammar_det:.0f}) but LLM found contextual appropriateness ({grammar_llm:.0f}). Fused: {grammar_fused:.1f}")
            else:
                notes.append(f"Grammar: Rule-based found fewer issues ({grammar_det:.0f}) than semantic analysis ({grammar_llm:.0f}). Fused: {grammar_fused:.1f}")
        
        # Clarity fusion note
        if abs(clarity_det - clarity_llm) > 15:
            if clarity_det < clarity_llm:
                notes.append(f"Clarity: Structural issues detected ({clarity_det:.0f}) but LLM found coherent flow ({clarity_llm:.0f}). May be rhetorical style. Fused: {clarity_fused:.1f}")
            else:
                notes.append(f"Clarity: Structure acceptable ({clarity_det:.0f}) but semantic flow has issues ({clarity_llm:.0f}). Fused: {clarity_fused:.1f}")
        
        if not notes:
            notes.append("Deterministic and LLM analyses aligned. Hybrid scoring applied successfully.")
        
        return " | ".join(notes)


# Convenience function for easy import
def fuse_scores(deterministic: Dict, llm: Dict) -> Dict:
    """
    Fuse deterministic and LLM scores
    
    Args:
        deterministic: Layer 1 scores
        llm: Layer 2 scores
        
    Returns:
        Fused evaluation with overall score
    """
    engine = FusionEngine()
    return engine.fuse_scores(deterministic, llm)
