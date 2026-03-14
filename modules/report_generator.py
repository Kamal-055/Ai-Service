"""
Report Generator
Creates structured evaluation reports with actionable improvement plans
"""

from typing import Dict, List


class ReportGenerator:
    """
    Generates comprehensive evaluation reports from hybrid analysis
    """
    
    def __init__(self):
        """Initialize report generator"""
        pass
    
    def generate_report(
        self,
        fused_results: Dict,
        deterministic: Dict,
        llm: Dict,
        metadata: Dict
    ) -> Dict:
        """
        Generate final structured evaluation report
        
        Args:
            fused_results: Results from fusion engine
            deterministic: Layer 1 analysis
            llm: Layer 2 analysis
            metadata: Additional info (word count, duration, etc.)
            
        Returns:
            Comprehensive evaluation report
        """
        overall_score = fused_results["overall_score"]
        grade = fused_results["grade"]
        fused_scores = fused_results["fused_scores"]
        llm_available = fused_results["llm_available"]
        
        # Generate improvement plan
        improvement_plan = self._generate_improvement_plan(
            fused_scores, deterministic, llm, llm_available
        )
        
        # Generate detailed breakdown
        detailed_breakdown = self._generate_detailed_breakdown(
            fused_scores, deterministic, llm
        )
        
        # Calculate contributions for each domain (how much each contributes to overall score)
        contributions = self._calculate_contributions(fused_scores, overall_score)
        
        # Get grade-based overall assessment
        overall_assessment = self._get_overall_assessment(grade)
        
        # Get persuasive message based on deterministic rhetoric score
        deterministic_rhetoric_score = deterministic.get("rhetorical_score", 0)
        persuasive_message = self._get_persuasive_message(deterministic_rhetoric_score)
        
        # Compile insights
        insights = self._compile_insights(
            fused_results, deterministic, llm, llm_available
        )
        
        report = {
            "overall_score": overall_score,
            "grade": grade,
            "overall_assessment": overall_assessment,
            "persuasive_message": persuasive_message,
            "speech_type": metadata.get("speech_type", "general"),
            
            "scores": {
                "overall": overall_score,
                "grammar": fused_scores.get("grammar", 0),
                "vocabulary": fused_scores.get("vocabulary", 0),
                "clarity": fused_scores.get("clarity", 0),
                "fluency": fused_scores.get("fluency", 0),
                "persuasiveness": fused_scores.get("persuasiveness", 0),
                "confidence": fused_scores.get("confidence", 0)
            },
            
            "contributions": contributions,
            
            "deterministic_analysis": {
                "grammar_score": deterministic.get("grammar_score", 0),
                "vocabulary_score": deterministic.get("vocabulary_score", 0),
                "fluency_score": deterministic.get("fluency_score", 0),
                "clarity_score": deterministic.get("clarity_score", 0),
                "rhetorical_score": deterministic.get("rhetorical_score", 0),
                "structural_errors": deterministic.get("structural_error_count", 0),
                "verb_construction_errors": deterministic.get("verb_construction_errors", 0),
                "lexical_diversity": deterministic.get("lexical_diversity", 0),
                "wpm": deterministic.get("wpm", 0),
                "filler_count": deterministic.get("filler_count", 0),
                "filler_rate": deterministic.get("filler_rate", 0),
                "rhetorical_devices": deterministic.get("rhetorical_patterns", {})
            },
            
            "llm_analysis": {
                "available": llm_available,
                "coherence_score": llm.get("coherence_score", 0) if llm_available else None,
                "semantic_grammar_score": llm.get("semantic_grammar_score", 0) if llm_available else None,
                "clarity_score": llm.get("clarity_score", 0) if llm_available else None,
                "argument_strength": llm.get("argument_strength", 0) if llm_available else None,
                "naturalness_score": llm.get("naturalness_score", 0) if llm_available else None,
                "summary_feedback": llm.get("summary_feedback", "") if llm_available else None,
                "provider": llm.get("provider", "none"),
                "model": llm.get("model", "none"),
                "response_time": llm.get("response_time", 0) if llm_available else None
            },
            
            "breakdown": detailed_breakdown,
            "insights": insights,
            "improvement_plan": improvement_plan,
            
            "metadata": {
                "word_count": metadata.get("word_count", 0),
                "duration_seconds": metadata.get("duration_seconds", 0),
                "wpm": metadata.get("wpm", 0),
                "transcription_confidence": metadata.get("transcription_confidence", 1.0),
                "analysis_mode": "hybrid" if llm_available else "deterministic_only"
            }
        }
        
        return report
    
    def _generate_improvement_plan(
        self,
        fused_scores: Dict,
        deterministic: Dict,
        llm: Dict,
        llm_available: bool
    ) -> List[str]:
        """
        Generate actionable improvement suggestions
        """
        suggestions = []
        
        # Grammar improvements
        grammar_score = fused_scores.get("grammar", 100)
        verb_errors = deterministic.get("verb_construction_errors", 0)
        structural_errors = deterministic.get("structural_error_count", 0)
        
        if grammar_score < 70:
            if verb_errors > 0:
                suggestions.append(
                    f"Fix {verb_errors} verb construction error(s). "
                    "Review auxiliary verb usage (e.g., 'am talking' not 'am talk')."
                )
            if structural_errors > 3:
                suggestions.append(
                    f"Address {structural_errors} structural issue(s). "
                    "Ensure sentences have complete subjects and verbs."
                )
            if grammar_score < 50:
                suggestions.append(
                    "Grammar score is low. Focus on basic sentence structure and verb agreement."
                )
        
        # Vocabulary improvements
        vocab_score = fused_scores.get("vocabulary", 100)
        lexical_diversity = deterministic.get("lexical_diversity", 1.0)
        
        if vocab_score < 70 or (lexical_diversity * 100) < 50:
            suggestions.append(
                f"Increase vocabulary variety (current diversity: {lexical_diversity * 100:.0f}%). "
                "Avoid repeating the same words; use synonyms."
            )
        
        # Fluency improvements
        fluency_score = fused_scores.get("fluency", 100)
        filler_count = deterministic.get("filler_count", 0)
        wpm = deterministic.get("wpm", 140)
        
        if fluency_score < 70:
            if filler_count > 5:
                suggestions.append(
                    f"Reduce filler words (um, uh, like). You used {filler_count}. "
                    "Aim for under 3 per 100 words."
                )
            if wpm < 120:
                suggestions.append(
                    f"Speak slightly faster ({wpm:.0f} WPM). "
                    "Aim for 120-150 WPM for better engagement."
                )
            elif wpm > 160:
                suggestions.append(
                    f"Slow down slightly ({wpm:.0f} WPM). "
                    "Aim for 120-150 WPM for clarity."
                )
        
        # Clarity improvements
        clarity_score = fused_scores.get("clarity", 100)
        
        if clarity_score < 70:
            if llm_available:
                llm_coherence = llm.get("coherence_score", 0)
                if llm_coherence < 60:
                    suggestions.append(
                        "Improve logical flow. Ensure ideas connect clearly. "
                        "Use transition words (therefore, however, moreover)."
                    )
            else:
                suggestions.append(
                    "Improve sentence clarity. Break long sentences into shorter ones."
                )
        
        # Persuasiveness improvements
        persuasion_score = fused_scores.get("persuasiveness", 100)
        rhetorical_devices = deterministic.get("rhetorical_patterns", {})
        
        # Get consistent persuasive message using DETERMINISTIC rhetoric score
        # (matches what's displayed in UI)
        deterministic_rhetoric_score = deterministic.get("rhetorical_score", persuasion_score)
        persuasive_message = self._get_persuasive_message(deterministic_rhetoric_score)
        suggestions.append(f"Persuasive Impact: {persuasive_message}")
        
        if persuasion_score < 60:
            if llm_available:
                arg_strength = llm.get("argument_strength", 0)
                if arg_strength > 0 and arg_strength < 60:
                    suggestions.append(
                        "Strengthen your argument with more evidence and reasoning. "
                        "Build logical connections between claims."
                    )
            
            # Fix: rhetorical_devices values are lists, not integers
            total_devices = sum(len(v) if isinstance(v, list) else 0 for v in rhetorical_devices.values()) if rhetorical_devices else 0
            if total_devices < 2:
                suggestions.append(
                    "Use rhetorical devices (repetition, parallel structure, tricolon) "
                    "to make your speech more memorable."
                )
        
        # Confidence improvements
        confidence_score = fused_scores.get("confidence", 100)
        
        if confidence_score < 70:
            suggestions.append(
                "Increase confidence by reducing hesitations and filler words. "
                "Practice your speech to build fluency."
            )
        
        # If no specific suggestions, provide general guidance
        if not suggestions:
            if grammar_score >= 90 and vocab_score >= 90 and fluency_score >= 90:
                suggestions.append("Excellent speech! Minor polish on pacing and advanced vocabulary could elevate it further.")
            else:
                suggestions.append("Good foundation. Focus on consistency across all domains.")
        
        # Limit to top 5 suggestions
        return suggestions[:5]
    
    def _generate_detailed_breakdown(
        self,
        fused_scores: Dict,
        deterministic: Dict,
        llm: Dict
    ) -> Dict:
        """
        Generate detailed domain-by-domain breakdown
        """
        breakdown = {}
        
        # Grammar breakdown
        grammar_det = deterministic.get("grammar_score", 0)
        grammar_llm = llm.get("semantic_grammar_score", 0)
        grammar_fused = fused_scores.get("grammar", 0)
        
        breakdown["grammar"] = {
            "fused_score": round(grammar_fused, 1),
            "rule_based": round(grammar_det, 1),
            "semantic": round(grammar_llm, 1) if llm.get("available") else None,
            "errors": {
                "structural": deterministic.get("structural_error_count", 0),
                "verb_construction": deterministic.get("verb_construction_errors", 0),
                "total": deterministic.get("error_count", 0)
            }
        }
        
        # Vocabulary breakdown
        vocab_det = deterministic.get("vocabulary_score", 0)
        vocab_fused = fused_scores.get("vocabulary", 0)
        
        breakdown["vocabulary"] = {
            "fused_score": round(vocab_fused, 1),
            "frequency_based": round(vocab_det, 1),
            "lexical_diversity": round(deterministic.get("lexical_diversity", 0), 1),
            "unique_words": deterministic.get("unique_word_count", 0)
        }
        
        # Fluency breakdown
        fluency_det = deterministic.get("fluency_score", 0)
        fluency_llm = llm.get("naturalness_score", 0)
        fluency_fused = fused_scores.get("fluency", 0)
        
        breakdown["fluency"] = {
            "fused_score": round(fluency_fused, 1),
            "deterministic": round(fluency_det, 1),
            "naturalness": round(fluency_llm, 1) if llm.get("available") else None,
            "wpm": deterministic.get("wpm", 0),
            "filler_count": deterministic.get("filler_count", 0),
            "filler_rate": round(deterministic.get("filler_rate", 0), 2)
        }
        
        # Clarity breakdown
        clarity_det = deterministic.get("clarity_score", 0)
        clarity_llm = llm.get("coherence_score", 0)
        clarity_fused = fused_scores.get("clarity", 0)
        
        breakdown["clarity"] = {
            "fused_score": round(clarity_fused, 1),
            "structural": round(clarity_det, 1),
            "coherence": round(clarity_llm, 1) if llm.get("available") else None
        }
        
        # Persuasiveness breakdown
        persuasion_fused = fused_scores.get("persuasiveness", 0)
        
        breakdown["persuasiveness"] = {
            "fused_score": round(persuasion_fused, 1),
            "rhetorical_devices": deterministic.get("rhetorical_patterns", {}),
            "argument_strength": round(llm.get("argument_strength", 0), 1) if llm.get("available") else None
        }
        
        return breakdown
    
    def _compile_insights(
        self,
        fused_results: Dict,
        deterministic: Dict,
        llm: Dict,
        llm_available: bool
    ) -> Dict:
        """
        Compile key insights from analysis
        """
        insights = {
            "strengths": fused_results["breakdown"].get("strengths", []),
            "weaknesses": fused_results["breakdown"].get("weaknesses", []),
            "fusion_notes": fused_results["breakdown"].get("fusion_notes", "")
        }
        
        # Add LLM feedback if available
        if llm_available:
            insights["llm_feedback"] = llm.get("summary_feedback", "")
        
        # Add key statistics
        insights["key_stats"] = {
            "word_count": deterministic.get("word_count", 0),
            "wpm": deterministic.get("wpm", 0),
            "lexical_diversity": round(deterministic.get("lexical_diversity", 0), 1),
            "error_rate": round(
                (deterministic.get("error_count", 0) / max(deterministic.get("word_count", 1), 1)) * 100,
                2
            )
        }
        
        return insights
    
    def _calculate_contributions(self, fused_scores: Dict, overall_score: float) -> Dict:
        """
        Calculate how much each domain contributes to the overall score
        
        Formula: contribution = (domain_score * domain_weight)
        
        CALIBRATED WEIGHTS:
        - Grammar: 30%
        - Fluency: 20%
        - Vocabulary: 20%
        - Clarity: 15%
        - Confidence: 15%
        """
        from config import DOMAIN_WEIGHTS
        
        contributions = {}
        
        for domain, weight in DOMAIN_WEIGHTS.items():
            domain_score = fused_scores.get(domain, 0)
            contribution = round(domain_score * weight, 1)
            contributions[domain] = contribution
        
        return contributions
    
    def _get_persuasive_message(self, persuasive_score: float) -> str:
        """
        Get consistent message for persuasive score
        
        MESSAGE CONSISTENCY RULES:
        < 30: "Limited persuasive techniques detected."
        30-70: "Moderate use of persuasive elements."
        > 70: "Strong persuasive impact."
        """
        if persuasive_score < 30:
            return "Limited persuasive techniques detected."
        elif 30 <= persuasive_score < 70:
            return "Moderate use of persuasive elements."
        else:
            return "Strong persuasive impact."
    
    def _get_overall_assessment(self, grade: str) -> str:
        """
        Get grade-based overall assessment message
        
        GRADE-BASED ASSESSMENT:
        A: "Excellent performance with strong control across all evaluation areas."
        B: "Good performance with minor areas for improvement."
        C: "Moderate performance. Noticeable weaknesses should be addressed."
        D: "Below average performance. Significant improvement required."
        E: "Poor performance. Major structural and delivery improvements needed."
        """
        if grade == "A":
            return "Excellent performance with strong control across all evaluation areas."
        elif grade == "B":
            return "Good performance with minor areas for improvement."
        elif grade == "C":
            return "Moderate performance. Noticeable weaknesses should be addressed."
        elif grade == "D":
            return "Below average performance. Significant improvement required."
        else:
            return "Poor performance. Major structural and delivery improvements needed."


# Convenience function
def generate_report(
    fused_results: Dict,
    deterministic: Dict,
    llm: Dict,
    metadata: Dict
) -> Dict:
    """
    Generate evaluation report
    
    Args:
        fused_results: Fusion engine output
        deterministic: Layer 1 analysis
        llm: Layer 2 analysis
        metadata: Additional information
        
    Returns:
        Comprehensive evaluation report
    """
    generator = ReportGenerator()
    return generator.generate_report(fused_results, deterministic, llm, metadata)
