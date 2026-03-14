"""
ML Speech Type Classifier
Classifies speech into categories: informative, persuasive, storytelling, conversational
"""

import re
from collections import Counter
import spacy

class SpeechTypeClassifier:
    def __init__(self):
        """Initialize classifier with keyword dictionaries and patterns"""
        
        # Load spaCy for additional analysis
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except:
            self.nlp = None
        
        # Keyword indicators for different speech types
        self.keywords = {
            "informative": [
                "according", "research", "study", "data", "fact", "evidence",
                "information", "definition", "explain", "describe", "demonstrate",
                "show", "indicate", "reveal", "found", "discovered", "analysis",
                "report", "statistics", "expert", "conclude", "summarize", "firstly",
                "secondly", "finally", "process", "method", "system", "theory",
                "concept", "principle", "example", "instance", "specifically"
            ],
            "persuasive": [
                "should", "must", "need", "believe", "think", "convince",
                "argue", "opinion", "agree", "disagree", "support", "oppose",
                "better", "best", "important", "crucial", "essential", "necessary",
                "convince", "urge", "encourage", "recommend", "suggest", "propose",
                "change", "action", "vote", "join", "help", "together", "you",
                "we", "our", "imagine", "consider", "right", "wrong", "justice"
            ],
            "storytelling": [
                "once", "story", "tale", "remember", "happened", "time", "day",
                "when", "then", "suddenly", "later", "before", "after", "finally",
                "character", "moment", "scene", "felt", "thought", "said", "told",
                "experience", "adventure", "journey", "realized", "discovered",
                "surprised", "excited", "scared", "happy", "sad", "emotional"
            ],
            "conversational": [
                "well", "so", "like", "you know", "i mean", "basically", "actually",
                "literally", "yeah", "right", "okay", "sure", "maybe", "probably",
                "guess", "kind of", "sort of", "whatever", "anyway", "honestly"
            ]
        }
        
        # Patterns for each speech type
        self.patterns = {
            "informative": [
                r"\b(according to|research shows|studies indicate|data suggests)\b",
                r"\b(in fact|for example|for instance|such as)\b",
                r"\b(first|second|third|finally|in conclusion)\b",
                r"\b\d+(\.\d+)?%\b",  # Percentages
                r"\b\d{4}\b",  # Years
            ],
            "persuasive": [
                r"\b(you should|we must|you need to|we need to)\b",
                r"\b(imagine|think about|consider this)\b",
                r"\b(don't you|wouldn't you|can't we)\b",  # Rhetorical questions
                r"\?",  # Questions in general
            ],
            "storytelling": [
                r"\b(once upon|one day|i remember when)\b",
                r"\b(he said|she said|they said|i said)\b",
                r"\b(suddenly|unexpectedly|to my surprise)\b",
            ]
        }
    
    def classify(self, transcript):
        """
        Classify speech type based on content analysis
        
        Args:
            transcript: Text transcript of speech
            
        Returns:
            Speech type string: 'informative', 'persuasive', 'storytelling', or 'conversational'
        """
        if not transcript or len(transcript.strip()) < 10:
            return "conversational"
        
        # Calculate scores for each type
        scores = {
            "informative": self._calculate_type_score(transcript, "informative"),
            "persuasive": self._calculate_type_score(transcript, "persuasive"),
            "storytelling": self._calculate_type_score(transcript, "storytelling"),
            "conversational": self._calculate_type_score(transcript, "conversational")
        }
        
        # Additional linguistic features
        if self.nlp:
            linguistic_features = self._analyze_linguistic_features(transcript)
            
            # Adjust scores based on linguistic features
            scores["informative"] += linguistic_features["factual_score"] * 10
            scores["persuasive"] += linguistic_features["imperative_score"] * 10
            scores["storytelling"] += linguistic_features["narrative_score"] * 10
            scores["conversational"] += linguistic_features["casual_score"] * 10
        
        # Determine dominant type
        max_score = max(scores.values())
        
        # If conversational score is high but another type is also high, choose the other
        if scores["conversational"] == max_score and max_score > 0:
            other_scores = {k: v for k, v in scores.items() if k != "conversational"}
            if other_scores and max(other_scores.values()) > max_score * 0.7:
                return max(other_scores, key=other_scores.get)
        
        # Return the type with highest score
        return max(scores, key=scores.get) if max_score > 0 else "conversational"
    
    def _calculate_type_score(self, transcript, speech_type):
        """Calculate score for a specific speech type"""
        text_lower = transcript.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        total_words = len(words)
        
        if total_words == 0:
            return 0
        
        score = 0
        
        # Keyword matching
        keywords = self.keywords.get(speech_type, [])
        keyword_count = sum(1 for word in words if word in keywords)
        score += (keyword_count / total_words) * 100
        
        # Pattern matching
        patterns = self.patterns.get(speech_type, [])
        for pattern in patterns:
            matches = len(re.findall(pattern, text_lower, re.IGNORECASE))
            score += matches * 2
        
        return score
    
    def _analyze_linguistic_features(self, transcript):
        """Analyze linguistic features using spaCy"""
        doc = self.nlp(transcript)
        
        features = {
            "factual_score": 0,
            "imperative_score": 0,
            "narrative_score": 0,
            "casual_score": 0
        }
        
        total_sentences = len(list(doc.sents))
        if total_sentences == 0:
            return features
        
        # Analyze each sentence
        for sent in doc.sents:
            # Factual indicators: lots of nouns, numbers, proper nouns
            nouns = [t for t in sent if t.pos_ in ["NOUN", "PROPN"]]
            nums = [t for t in sent if t.pos_ == "NUM"]
            if len(nouns) > 3 or len(nums) > 0:
                features["factual_score"] += 1
            
            # Imperative indicators: modal verbs, imperatives
            modals = [t for t in sent if t.tag_ == "MD"]  # Modal verbs
            imperatives = [t for t in sent if t.dep_ == "ROOT" and t.pos_ == "VERB" and t.tag_ == "VB"]
            if len(modals) > 0 or len(imperatives) > 0:
                features["imperative_score"] += 1
            
            # Narrative indicators: past tense verbs, personal pronouns
            past_verbs = [t for t in sent if t.pos_ == "VERB" and t.tag_ in ["VBD", "VBN"]]
            pronouns = [t for t in sent if t.pos_ == "PRON" and t.text.lower() in ["i", "he", "she", "we", "they"]]
            if len(past_verbs) > 1 and len(pronouns) > 0:
                features["narrative_score"] += 1
            
            # Casual indicators: contractions, interjections
            contractions = [t for t in sent if "'" in t.text]
            interjections = [t for t in sent if t.pos_ == "INTJ"]
            if len(contractions) > 0 or len(interjections) > 0:
                features["casual_score"] += 1
        
        # Normalize by sentence count
        for key in features:
            features[key] = features[key] / total_sentences
        
        return features
    
    def get_speech_characteristics(self, transcript, speech_type):
        """
        Get additional characteristics about the speech
        
        Args:
            transcript: Text transcript
            speech_type: Classified speech type
            
        Returns:
            Dictionary of characteristics
        """
        if not self.nlp:
            return {}
        
        doc = self.nlp(transcript)
        
        characteristics = {
            "formality": self._assess_formality(doc),
            "emotion_level": self._assess_emotion(doc),
            "engagement_level": self._assess_engagement(doc, speech_type)
        }
        
        return characteristics
    
    def _assess_formality(self, doc):
        """Assess formality level (0-100)"""
        # Factors: advanced vocabulary, long sentences, no contractions
        words = [token for token in doc if token.is_alpha]
        contractions = [token for token in doc if "'" in token.text]
        
        avg_word_length = sum(len(token.text) for token in words) / len(words) if words else 0
        contraction_ratio = len(contractions) / len(words) if words else 0
        
        formality = (avg_word_length - 3) * 15
        formality -= contraction_ratio * 50
        
        return max(0, min(100, formality))
    
    def _assess_emotion(self, doc):
        """Assess emotional intensity (0-100)"""
        # Factors: exclamation marks, adjectives, adverbs
        text = doc.text
        exclamations = text.count("!")
        
        adjectives = [token for token in doc if token.pos_ == "ADJ"]
        adverbs = [token for token in doc if token.pos_ == "ADV"]
        
        total_words = len([t for t in doc if t.is_alpha])
        descriptive_ratio = (len(adjectives) + len(adverbs)) / total_words if total_words else 0
        
        emotion = exclamations * 10 + descriptive_ratio * 100
        
        return max(0, min(100, emotion))
    
    def _assess_engagement(self, doc, speech_type):
        """Assess audience engagement level (0-100)"""
        # Factors: questions, direct address, imperatives
        questions = doc.text.count("?")
        
        # Direct address (you, your, we, our)
        direct_words = [t for t in doc if t.text.lower() in ["you", "your", "we", "our", "us"]]
        
        total_words = len([t for t in doc if t.is_alpha])
        direct_ratio = len(direct_words) / total_words if total_words else 0
        
        engagement = questions * 10 + direct_ratio * 100
        
        # Boost for persuasive speech
        if speech_type == "persuasive":
            engagement *= 1.2
        
        return max(0, min(100, engagement))
