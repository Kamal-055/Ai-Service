"""
Rhetorical Device Detection Module
Identifies persuasive patterns and rhetorical structures
"""

import spacy
import re
from collections import Counter
from typing import List, Dict, Tuple


class RhetoricalDeviceDetector:
    """
    Detects rhetorical devices in speech transcripts
    Used to prevent penalizing intentional persuasive techniques
    """
    
    def __init__(self, nlp=None):
        """Initialize with spaCy model"""
        self.nlp = nlp or spacy.load("en_core_web_sm")
    
    def detect_devices(self, text: str) -> Dict:
        """
        Detect all rhetorical devices in text
        
        Returns:
            Dict with detected devices and persuasive score
        """
        doc = self.nlp(text)
        
        devices = {
            "anaphora": self._detect_anaphora(doc),
            "epistrophe": self._detect_epistrophe(doc),
            "parallelism": self._detect_parallelism(doc),
            "rhetorical_questions": self._detect_rhetorical_questions(doc),
            "tricolon": self._detect_tricolon(doc),
            "repetition": self._detect_repetition(doc),
            "emotional_appeals": self._detect_emotional_appeals(doc)
        }
        
        # Calculate persuasive structure score
        persuasive_score = self._calculate_persuasive_score(devices)
        
        # Determine if speech is highly rhetorical
        is_rhetorical = self._is_rhetorical_speech(devices)
        
        return {
            "rhetorical_devices": devices,
            "persuasive_score": persuasive_score,
            "is_rhetorical_speech": is_rhetorical,
            "device_count": sum(len(v) if isinstance(v, list) else 0 for v in devices.values())
        }
    
    def _detect_anaphora(self, doc) -> List[Dict]:
        """
        Detect anaphora: repetition at the beginning of consecutive sentences
        Example: "We shall fight... We shall never surrender..."
        """
        anaphora_instances = []
        sentences = list(doc.sents)
        
        for i in range(len(sentences) - 1):
            sent1 = sentences[i]
            sent2 = sentences[i + 1]
            
            # Get first 2-3 words of each sentence
            words1 = [t.text.lower() for t in sent1 if not t.is_punct][:3]
            words2 = [t.text.lower() for t in sent2 if not t.is_punct][:3]
            
            if len(words1) >= 2 and len(words2) >= 2:
                # Check for 2-word match
                if words1[:2] == words2[:2]:
                    anaphora_instances.append({
                        "type": "anaphora",
                        "repeated_phrase": " ".join(words1[:2]),
                        "sentences": [sent1.text, sent2.text],
                        "confidence": "high"
                    })
        
        return anaphora_instances
    
    def _detect_epistrophe(self, doc) -> List[Dict]:
        """
        Detect epistrophe: repetition at the end of consecutive sentences
        Example: "... of the people, by the people, for the people"
        """
        epistrophe_instances = []
        sentences = list(doc.sents)
        
        for i in range(len(sentences) - 1):
            sent1 = sentences[i]
            sent2 = sentences[i + 1]
            
            # Get last 2-3 words of each sentence (excluding punctuation)
            words1 = [t.text.lower() for t in sent1 if not t.is_punct][-3:]
            words2 = [t.text.lower() for t in sent2 if not t.is_punct][-3:]
            
            if len(words1) >= 2 and len(words2) >= 2:
                # Check for 2-word match at end
                if words1[-2:] == words2[-2:]:
                    epistrophe_instances.append({
                        "type": "epistrophe",
                        "repeated_phrase": " ".join(words1[-2:]),
                        "sentences": [sent1.text, sent2.text],
                        "confidence": "high"
                    })
        
        return epistrophe_instances
    
    def _detect_parallelism(self, doc) -> List[Dict]:
        """
        Detect parallel structure: similar grammatical patterns
        Example: "Ask not what your country can do for you—ask what you can do for your country"
        """
        parallelism_instances = []
        sentences = list(doc.sents)
        
        for i in range(len(sentences) - 1):
            sent1 = sentences[i]
            sent2 = sentences[i + 1]
            
            # Extract POS patterns
            pos_pattern1 = [t.pos_ for t in sent1 if not t.is_punct]
            pos_pattern2 = [t.pos_ for t in sent2 if not t.is_punct]
            
            # Check if patterns are similar (at least 60% match)
            if len(pos_pattern1) > 3 and len(pos_pattern2) > 3:
                min_len = min(len(pos_pattern1), len(pos_pattern2))
                matches = sum(1 for a, b in zip(pos_pattern1[:min_len], pos_pattern2[:min_len]) if a == b)
                similarity = matches / min_len
                
                if similarity >= 0.6:
                    parallelism_instances.append({
                        "type": "parallelism",
                        "sentences": [sent1.text, sent2.text],
                        "similarity": similarity,
                        "confidence": "high" if similarity >= 0.75 else "medium"
                    })
        
        return parallelism_instances
    
    def _detect_rhetorical_questions(self, doc) -> List[Dict]:
        """
        Detect rhetorical questions (questions not meant to be answered)
        """
        rhetorical_questions = []
        
        for sent in doc.sents:
            sent_text = sent.text.strip()
            
            # Check if it's a question
            if sent_text.endswith('?'):
                # Rhetorical questions often:
                # 1. Start with "Who", "What", "How", "Why"
                # 2. Are not followed by an answer
                # 3. Are emphatic or emotional
                
                first_word = sent[0].text.lower()
                rhetorical_markers = ['who', 'what', 'how', 'why', 'can', 'should', 'would', 'could']
                
                if first_word in rhetorical_markers:
                    rhetorical_questions.append({
                        "type": "rhetorical_question",
                        "question": sent_text,
                        "marker": first_word,
                        "confidence": "medium"
                    })
        
        return rhetorical_questions
    
    def _detect_tricolon(self, doc) -> List[Dict]:
        """
        Detect tricolon: series of three parallel elements
        Example: "Life, liberty, and the pursuit of happiness"
        """
        tricolon_instances = []
        
        for sent in doc.sents:
            # Look for lists with exactly 3 items
            conj_count = sum(1 for t in sent if t.dep_ == "cc" and t.text.lower() in ["and", "or"])
            
            if conj_count >= 1:
                # Find coordinated elements
                coords = [t for t in sent if t.dep_ == "conj"]
                
                if len(coords) == 2:  # Typically means 3 items (head + 2 conj)
                    # Check if they have similar structure
                    heads = [c.head for c in coords]
                    if heads and all(h.pos_ == heads[0].pos_ for h in heads):
                        tricolon_instances.append({
                            "type": "tricolon",
                            "elements": [heads[0].text] + [c.text for c in coords],
                            "sentence": sent.text,
                            "confidence": "high"
                        })
        
        return tricolon_instances
    
    def _detect_repetition(self, doc) -> List[Dict]:
        """
        Detect intentional word/phrase repetition for emphasis
        """
        repetition_instances = []
        
        # Count word frequencies (excluding stop words and punctuation)
        words = [t.text.lower() for t in doc if not t.is_stop and not t.is_punct and len(t.text) > 3]
        word_counts = Counter(words)
        
        # Find words repeated more than expected
        total_words = len(words)
        for word, count in word_counts.items():
            if count >= 3:  # Repeated at least 3 times
                frequency = count / total_words
                
                # If a word appears more than 3% of the time, it's likely emphatic
                if frequency > 0.03:
                    repetition_instances.append({
                        "type": "emphatic_repetition",
                        "word": word,
                        "count": count,
                        "frequency": frequency,
                        "confidence": "high" if count >= 4 else "medium"
                    })
        
        return repetition_instances
    
    def _detect_emotional_appeals(self, doc) -> List[Dict]:
        """
        Detect emotional/pathos-based language
        """
        emotional_appeals = []
        
        # Emotional keywords
        emotional_words = {
            'positive': ['hope', 'dream', 'believe', 'inspire', 'empower', 'triumph', 'victory', 'peace', 'love', 'joy'],
            'negative': ['fear', 'danger', 'threat', 'crisis', 'suffer', 'pain', 'loss', 'destroy', 'tragedy'],
            'urgent': ['must', 'urgent', 'critical', 'imperative', 'essential', 'vital', 'crucial', 'now']
        }
        
        for category, words in emotional_words.items():
            found_words = []
            for token in doc:
                if token.text.lower() in words:
                    found_words.append(token.text)
            
            if found_words:
                emotional_appeals.append({
                    "type": "emotional_appeal",
                    "category": category,
                    "words": found_words,
                    "count": len(found_words),
                    "confidence": "high" if len(found_words) >= 2 else "medium"
                })
        
        return emotional_appeals
    
    def _calculate_persuasive_score(self, devices: Dict) -> float:
        """
        Calculate overall persuasive structure score
        Based on number and types of rhetorical devices
        """
        score = 0.0
        
        # Weighted scoring for different devices
        weights = {
            "anaphora": 10,
            "epistrophe": 10,
            "parallelism": 8,
            "rhetorical_questions": 5,
            "tricolon": 8,
            "repetition": 6,
            "emotional_appeals": 7
        }
        
        for device_type, instances in devices.items():
            if isinstance(instances, list) and instances:
                count = len(instances)
                weight = weights.get(device_type, 5)
                score += count * weight
        
        # Normalize to 0-100 scale
        score = min(100, score)
        
        return score
    
    def _is_rhetorical_speech(self, devices: Dict) -> bool:
        """
        Determine if speech is highly rhetorical/persuasive
        """
        total_devices = sum(len(v) if isinstance(v, list) else 0 for v in devices.values())
        
        # Consider rhetorical if it has 3+ devices
        return total_devices >= 3
