"""
Adaptive Feedback Generation Module
Generates dynamic, non-static feedback based on actual speech analysis
"""

import random

class FeedbackGenerator:
    def __init__(self):
        """Initialize feedback generator with thresholds"""
        self.thresholds = {
            "grammar_error_rate_high": 15.0,
            "grammar_error_rate_medium": 8.0,
            "filler_frequency_high": 5.0,
            "filler_frequency_medium": 3.0,
            "lexical_diversity_low": 40.0,
            "lexical_diversity_medium": 60.0,
            "sentence_length_short": 8.0,
            "sentence_length_long": 20.0,
            "words_per_minute_slow": 120,
            "words_per_minute_fast": 160,
            "repetition_high": 20.0
        }
    
    def generate(self, transcript, metrics, speech_type, detected_issues):
        """
        Generate adaptive feedback based on actual metrics and detected issues
        
        Args:
            transcript: Original transcript text
            metrics: Dictionary of calculated metrics
            speech_type: Classified speech type
            detected_issues: Dictionary of detected issues
            
        Returns:
            Comprehensive feedback dictionary
        """
        feedback = {
            "grammar": self._generate_grammar_feedback(metrics, detected_issues),
            "fluency": self._generate_fluency_feedback(metrics, transcript),
            "vocabulary": self._generate_vocabulary_feedback(metrics, detected_issues),
            "confidence": self._generate_confidence_feedback(metrics, detected_issues),
            "clarity": self._generate_clarity_feedback(metrics, speech_type),
            "improvement_plan": []
        }
        
        # Generate improvement plan based on weakest areas
        feedback["improvement_plan"] = self._create_improvement_plan(metrics, speech_type, feedback)
        
        return feedback
    
    def _generate_grammar_feedback(self, metrics, detected_issues):
        """Generate grammar-specific feedback"""
        error_rate = metrics["grammar_error_rate"]
        grammar_errors = detected_issues.get("grammar_errors", [])
        
        feedback = {
            "summary": "",
            "details": [],
            "suggestions": [],
            "examples": []
        }
        
        # Adaptive summary based on error rate
        if error_rate > self.thresholds["grammar_error_rate_high"]:
            feedback["summary"] = f"Your grammar needs significant improvement. Detected {len(grammar_errors)} grammatical issues with an error rate of {error_rate}%."
        elif error_rate > self.thresholds["grammar_error_rate_medium"]:
            feedback["summary"] = f"Your grammar is decent but could be better. Found {len(grammar_errors)} issues with an error rate of {error_rate}%."
        elif error_rate > 0:
            feedback["summary"] = f"Your grammar is generally good with only {len(grammar_errors)} minor issues ({error_rate}% error rate)."
        else:
            feedback["summary"] = "Excellent grammar! No significant errors detected."
        
        # Provide specific examples from detected issues
        if grammar_errors:
            # Group by error type
            error_types = {}
            for error in grammar_errors:
                error_type = error["type"]
                if error_type not in error_types:
                    error_types[error_type] = []
                error_types[error_type].append(error)
            
            # Generate details for each error type
            for error_type, errors in error_types.items():
                count = len(errors)
                
                if error_type == "subject_verb_agreement":
                    feedback["details"].append(
                        f"Found {count} subject-verb agreement issue(s). Example: \"{errors[0]['sentence']}\""
                    )
                    feedback["suggestions"].append(
                        "Review subject-verb agreement rules. Singular subjects need singular verbs, plural subjects need plural verbs."
                    )
                    feedback["examples"].append({
                        "issue": errors[0]["issue"],
                        "original": errors[0]["sentence"]
                    })
                
                elif error_type == "missing_article":
                    feedback["details"].append(
                        f"Detected {count} instance(s) of possibly missing articles. Example: \"{errors[0]['sentence']}\""
                    )
                    feedback["suggestions"].append(
                        "Remember to use articles (a, an, the) before singular countable nouns."
                    )
                
                elif error_type == "repeated_word":
                    feedback["details"].append(
                        f"Found {count} repeated word(s). Example: \"{errors[0]['sentence']}\""
                    )
                    feedback["suggestions"].append(
                        "Avoid accidentally repeating words. Proofread your speech or slow down."
                    )
                
                elif error_type == "tense_inconsistency":
                    feedback["details"].append(
                        f"Detected {count} potential tense inconsistency/ies."
                    )
                    feedback["suggestions"].append(
                        "Maintain consistent verb tenses throughout your speech unless there's a clear time shift."
                    )
        
        # Add general suggestions if error rate is high
        if error_rate > self.thresholds["grammar_error_rate_high"]:
            feedback["suggestions"].append("Practice speaking slowly and deliberately to reduce grammar errors.")
            feedback["suggestions"].append("Consider reviewing basic grammar rules before important presentations.")
        
        return feedback
    
    def _generate_fluency_feedback(self, metrics, transcript):
        """Generate fluency-specific feedback"""
        wpm = metrics["words_per_minute"]
        continuity = metrics.get("sentence_continuity_score", 0)
        
        feedback = {
            "summary": "",
            "details": [],
            "suggestions": []
        }
        
        # Words per minute analysis
        if wpm == 0:
            feedback["summary"] = "Unable to calculate speech rate."
        elif wpm < self.thresholds["words_per_minute_slow"]:
            feedback["summary"] = f"Your speech rate is {wpm} words per minute, which is slower than average."
            feedback["details"].append(f"The average conversational pace is 120-160 WPM. You're at {wpm} WPM.")
            feedback["suggestions"].append("Practice speaking with more confidence and less hesitation.")
            feedback["suggestions"].append("Prepare your content well to reduce pauses and thinking time.")
        elif wpm > self.thresholds["words_per_minute_fast"]:
            feedback["summary"] = f"Your speech rate is {wpm} words per minute, which is faster than average."
            feedback["details"].append(f"You're speaking at {wpm} WPM. This may make it hard for listeners to follow.")
            feedback["suggestions"].append("Slow down to ensure your audience can absorb the information.")
            feedback["suggestions"].append("Practice deliberate pacing and add strategic pauses.")
        else:
            feedback["summary"] = f"Your speech rate of {wpm} words per minute is well-paced and natural."
            feedback["details"].append("Your speaking speed is in the ideal range for clear communication.")
        
        # Sentence continuity
        if continuity < 20:
            feedback["details"].append(
                f"Your sentences are quite isolated (continuity score: {continuity}%). Consider using more connecting words."
            )
            feedback["suggestions"].append(
                "Use transition words like 'however', 'moreover', 'therefore' to connect ideas smoothly."
            )
        
        return feedback
    
    def _generate_vocabulary_feedback(self, metrics, detected_issues):
        """Generate vocabulary-specific feedback"""
        lexical_diversity = metrics["lexical_diversity"]
        advanced_ratio = metrics["advanced_vocab_ratio"]
        repetition = metrics["repetition_score"]
        repeated_words = detected_issues.get("repeated_words", [])
        
        feedback = {
            "summary": "",
            "details": [],
            "suggestions": [],
            "repeated_words_list": []
        }
        
        # Lexical diversity analysis
        if lexical_diversity < self.thresholds["lexical_diversity_low"]:
            feedback["summary"] = f"Your vocabulary diversity is limited ({lexical_diversity}%). You're reusing the same words frequently."
            feedback["suggestions"].append("Expand your vocabulary by reading more and learning synonyms.")
            feedback["suggestions"].append("Before speaking, think of alternative ways to express the same idea.")
        elif lexical_diversity < self.thresholds["lexical_diversity_medium"]:
            feedback["summary"] = f"Your vocabulary diversity is moderate ({lexical_diversity}%). There's room for improvement."
            feedback["suggestions"].append("Challenge yourself to use more varied vocabulary.")
        else:
            feedback["summary"] = f"Excellent vocabulary diversity ({lexical_diversity}%)! You use varied words effectively."
        
        # Advanced vocabulary
        if advanced_ratio > 2.0:
            feedback["details"].append(
                f"You used advanced vocabulary in {advanced_ratio}% of your speech. Well done!"
            )
        elif advanced_ratio > 0.5:
            feedback["details"].append(
                f"You used some advanced vocabulary ({advanced_ratio}%). Consider incorporating more sophisticated terms."
            )
        else:
            feedback["details"].append(
                f"Your vocabulary is quite basic ({advanced_ratio}% advanced words). Try to incorporate more sophisticated terms."
            )
            feedback["suggestions"].append(
                "Study topic-specific terminology and practice using formal language."
            )
        
        # Repetition analysis
        if repetition > self.thresholds["repetition_high"]:
            feedback["details"].append(
                f"High repetition detected ({repetition}% repetition score). You're overusing certain words."
            )
            
            if repeated_words:
                top_repeated = repeated_words[:5]
                feedback["repeated_words_list"] = top_repeated
                words_list = ", ".join([f"'{w['word']}' ({w['count']}x)" for w in top_repeated])
                feedback["details"].append(f"Most repeated words: {words_list}")
                feedback["suggestions"].append(
                    f"You overused these words: {words_list}. Find synonyms to add variety."
                )
        
        return feedback
    
    def _generate_confidence_feedback(self, metrics, detected_issues):
        """Generate confidence-related feedback (filler words)"""
        filler_freq = metrics["filler_frequency"]
        filler_instances = detected_issues.get("filler_words_detected", [])
        
        feedback = {
            "summary": "",
            "details": [],
            "suggestions": [],
            "common_fillers": []
        }
        
        if filler_freq > self.thresholds["filler_frequency_high"]:
            feedback["summary"] = f"You use filler words frequently ({filler_freq} per 100 words), which may indicate nervousness or lack of preparation."
            feedback["suggestions"].append("Practice your speech multiple times to build confidence and reduce fillers.")
            feedback["suggestions"].append("When you feel inclined to say 'um' or 'like', pause silently instead.")
            feedback["suggestions"].append("Record yourself practicing and count your filler words to become aware of the habit.")
        elif filler_freq > self.thresholds["filler_frequency_medium"]:
            feedback["summary"] = f"You use a moderate amount of filler words ({filler_freq} per 100 words). This is common but can be improved."
            feedback["suggestions"].append("Be more mindful of filler words. A brief pause is better than 'um' or 'uh'.")
            feedback["suggestions"].append("Slow down slightly and think before speaking to reduce fillers.")
        elif filler_freq > 1.0:
            feedback["summary"] = f"Your use of filler words is minimal ({filler_freq} per 100 words). Well done!"
            feedback["suggestions"].append("Continue being mindful of unnecessary fillers.")
        else:
            feedback["summary"] = "Excellent! You speak with confidence and minimal filler words."
        
        # List common fillers detected
        if filler_instances:
            filler_summary = {}
            for instance in filler_instances:
                filler = instance["filler"]
                filler_summary[filler] = filler_summary.get(filler, 0) + 1
            
            feedback["common_fillers"] = [
                {"word": word, "count": count} 
                for word, count in sorted(filler_summary.items(), key=lambda x: x[1], reverse=True)
            ]
            
            if feedback["common_fillers"]:
                top_filler = feedback["common_fillers"][0]
                feedback["details"].append(
                    f"Your most frequent filler is '{top_filler['word']}' (used {top_filler['count']} times)."
                )
        
        return feedback
    
    def _generate_clarity_feedback(self, metrics, speech_type):
        """Generate clarity-related feedback"""
        avg_length = metrics["avg_sentence_length"]
        complexity = metrics["sentence_complexity_score"]
        
        feedback = {
            "summary": "",
            "details": [],
            "suggestions": []
        }
        
        # Sentence length analysis
        if avg_length < self.thresholds["sentence_length_short"]:
            feedback["summary"] = f"Your sentences are quite short (avg {avg_length} words). This can sound choppy."
            feedback["suggestions"].append("Try combining related ideas into longer, more complex sentences.")
            feedback["suggestions"].append("Use conjunctions to connect thoughts smoothly.")
        elif avg_length > self.thresholds["sentence_length_long"]:
            feedback["summary"] = f"Your sentences are quite long (avg {avg_length} words). This may reduce clarity."
            feedback["suggestions"].append("Break long sentences into shorter, clearer statements.")
            feedback["suggestions"].append("Each sentence should express one main idea clearly.")
        else:
            feedback["summary"] = f"Your sentence length is well-balanced (avg {avg_length} words)."
        
        # Complexity feedback based on speech type
        if speech_type == "informative":
            if complexity > 60:
                feedback["details"].append(
                    f"For informative speech, your complexity ({complexity}/100) is good but ensure clarity isn't sacrificed."
                )
            else:
                feedback["details"].append(
                    "Your information is presented clearly with appropriate sentence structure."
                )
        elif speech_type == "persuasive":
            if complexity < 40:
                feedback["details"].append(
                    f"For persuasive speech, consider adding more sophisticated sentence structures (current complexity: {complexity}/100)."
                )
                feedback["suggestions"].append(
                    "Use rhetorical devices and varied sentence structures to be more compelling."
                )
        
        return feedback
    
    def _create_improvement_plan(self, metrics, speech_type, feedback):
        """Create actionable improvement plan based on weakest areas"""
        plan = []
        
        # Identify weak areas
        weak_areas = []
        
        if metrics["grammar_accuracy"] < 85:
            weak_areas.append(("grammar", metrics["grammar_accuracy"]))
        if metrics["filler_frequency"] > self.thresholds["filler_frequency_medium"]:
            weak_areas.append(("confidence", 100 - metrics["filler_frequency"] * 10))
        if metrics["lexical_diversity"] < self.thresholds["lexical_diversity_medium"]:
            weak_areas.append(("vocabulary", metrics["lexical_diversity"]))
        if metrics["words_per_minute"] < 100 or metrics["words_per_minute"] > 180:
            weak_areas.append(("fluency", max(0, 100 - abs(140 - metrics["words_per_minute"]))))
        
        # Sort by weakest
        weak_areas.sort(key=lambda x: x[1])
        
        # Priority 1: Address weakest area
        if weak_areas:
            weakest = weak_areas[0][0]
            
            if weakest == "grammar":
                plan.append({
                    "priority": 1,
                    "area": "Grammar",
                    "action": "Review basic grammar rules, especially subject-verb agreement",
                    "exercise": "Practice speaking slowly and record yourself to catch errors"
                })
            elif weakest == "confidence":
                plan.append({
                    "priority": 1,
                    "area": "Filler Word Control",
                    "action": "Replace filler words with brief pauses",
                    "exercise": "Practice your speech 5-10 times before delivery"
                })
            elif weakest == "vocabulary":
                plan.append({
                    "priority": 1,
                    "area": "Vocabulary Expansion",
                    "action": "Learn 5 new synonyms for your most repeated words",
                    "exercise": "Read articles in your speech topic and note advanced vocabulary"
                })
            elif weakest == "fluency":
                plan.append({
                    "priority": 1,
                    "area": "Speech Pacing",
                    "action": f"Target 130-150 words per minute (you're at {metrics['words_per_minute']} WPM)",
                    "exercise": "Practice with a timer to develop natural pacing"
                })
        
        # Priority 2: General improvement
        plan.append({
            "priority": 2,
            "area": "Overall Confidence",
            "action": "Practice your speech multiple times before delivery",
            "exercise": "Record yourself and listen back to identify patterns"
        })
        
        # Priority 3: Advanced technique based on speech type
        if speech_type == "persuasive":
            plan.append({
                "priority": 3,
                "area": "Persuasive Technique",
                "action": "Use more emotional appeals and rhetorical questions",
                "exercise": "Study persuasive speeches and note their techniques"
            })
        elif speech_type == "informative":
            plan.append({
                "priority": 3,
                "area": "Information Structure",
                "action": "Use clear transitions between topics",
                "exercise": "Outline your speech with explicit signposting"
            })
        
        return plan
