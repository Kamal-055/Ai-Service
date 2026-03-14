"""
Vocabulary Analysis Module - Frequency-Based with Proper Tokenization
Uses word frequency data and spaCy tokenization ONLY to prevent concatenation bugs
"""

import spacy
from collections import Counter
from typing import Dict, List, Set


class VocabularyAnalyzer:
    """
    Analyzes vocabulary sophistication using frequency-based approach
    CRITICAL: Uses spaCy tokenization ONLY to fix word concatenation bug
    """
    
    def __init__(self, nlp=None):
        """Initialize with spaCy model"""
        self.nlp = nlp or spacy.load("en_core_web_sm")
        
        # Common words (top 2000 - should be in everyone's vocabulary)
        self.common_words = self._load_common_words()
        
        # Academic words (Academic Word List - commonly used in formal contexts)
        self.academic_words = self._load_academic_words()
    
    def analyze_vocabulary(self, text: str) -> Dict:
        """
        Analyze vocabulary sophistication with proper tokenization
        ZERO-PROTECTION: All divisions protected, never returns undefined
        
        Returns:
            Dict with vocabulary metrics and score - NO UNDEFINED VALUES
        """
        # DEFENSIVE: handle empty input
        if not text or not isinstance(text, str) or not text.strip():
            return self._return_empty_result()
        
        # CRITICAL: Use spaCy doc for tokenization (fixes concatenation bug)
        try:
            doc = self.nlp(text)
        except Exception:
            return self._return_empty_result()
        
        # Extract content words using spaCy ONLY
        # Filter: is_alpha (no punctuation), not is_stop, length > 2
        content_words = [
            token for token in doc 
            if token.is_alpha  # CRITICAL: Prevents concatenation
            and not token.is_stop 
            and len(token.text) > 2
            and token.pos_ in ["NOUN", "VERB", "ADJ", "ADV"]
        ]
        
        # ZERO-PROTECTION: Check if we have enough data
        if not content_words or len(content_words) == 0:
            return self._return_empty_result()
        
        # Categorize words by frequency
        word_distribution = self._categorize_words(content_words)
        
        # Calculate lexical diversity with ZERO-PROTECTION
        unique_count = len(set(w.lemma_.lower() for w in content_words))
        total_count = len(content_words)
        
        # ZERO-PROTECTION for division
        lexical_diversity = unique_count / total_count if total_count > 0 else 0.0
        
        # Detect sophisticated usage
        sophisticated_usage = self._detect_sophisticated_usage(doc, content_words)
        
        # Calculate vocabulary score
        vocab_score = self._calculate_vocabulary_score(
            word_distribution, lexical_diversity, sophisticated_usage
        )
        
        # VALIDATION: Ensure all values are valid numbers (not undefined/None)
        return {
            "vocabulary_score": round(float(vocab_score), 1),
            "lexical_diversity": round(float(lexical_diversity), 3),
            "word_distribution": word_distribution,
            "sophisticated_usage": sophisticated_usage,
            "unique_word_count": int(unique_count),
            "total_content_words": int(total_count),
            "assessment": self._assess_vocabulary(vocab_score)
        }
    
    def _return_empty_result(self) -> Dict:
        """Return safe empty result with no undefined values"""
        return {
            "vocabulary_score": 50.0,
            "lexical_diversity": 0.0,
            "word_distribution": {
                "common_count": 0,
                "common_percentage": 0.0,
                "academic_count": 0,
                "academic_percentage": 0.0,
                "advanced_count": 0,
                "advanced_percentage": 0.0,
                "examples": {"academic": [], "advanced": []}
            },
            "sophisticated_usage": {"count": 0, "examples": []},
            "unique_word_count": 0,
            "total_content_words": 0,
            "assessment": "insufficient_data"
        }
    
    def _load_common_words(self) -> Set[str]:
        """
        Load common words (top 2000 most frequent English words)
        In production, this would load from a file or database
        """
        # Simplified list - in production use proper frequency data
        common = {
            'time', 'person', 'year', 'way', 'day', 'thing', 'man', 'world', 'life', 'hand',
            'part', 'child', 'eye', 'woman', 'place', 'work', 'week', 'case', 'point', 'government',
            'company', 'number', 'group', 'problem', 'fact', 'good', 'new', 'first', 'last', 'long',
            'great', 'little', 'own', 'other', 'old', 'right', 'big', 'high', 'different', 'small',
            'large', 'next', 'early', 'young', 'important', 'few', 'public', 'bad', 'same', 'able',
            'be', 'have', 'do', 'say', 'get', 'make', 'go', 'know', 'take', 'see', 'come', 'think',
            'look', 'want', 'give', 'use', 'find', 'tell', 'ask', 'work', 'seem', 'feel', 'try',
            'leave', 'call', 'good', 'new', 'first', 'last', 'long', 'great', 'little', 'own',
            'well', 'also', 'back', 'even', 'only', 'just', 'now', 'very', 'too', 'more', 'most'
        }
        return common
    
    def _load_academic_words(self) -> Set[str]:
        """
        Load Academic Word List (AWL)
        These are words commonly used in academic and formal contexts
        """
        academic = {
            'analyze', 'approach', 'assess', 'assume', 'authority', 'available', 'benefit', 'concept',
            'consistent', 'constitute', 'context', 'contract', 'create', 'data', 'define', 'derive',
            'distribute', 'economy', 'environment', 'establish', 'estimate', 'evident', 'export',
            'factor', 'finance', 'formula', 'function', 'identify', 'income', 'indicate', 'individual',
            'interpret', 'involve', 'issue', 'labor', 'legal', 'legislate', 'major', 'method',
            'occur', 'percent', 'period', 'policy', 'principle', 'proceed', 'process', 'require',
            'research', 'respond', 'role', 'section', 'sector', 'significant', 'similar', 'source',
            'specific', 'structure', 'theory', 'vary', 'achieve', 'acquire', 'administrate', 'affect',
            'appropriate', 'aspect', 'assist', 'category', 'chapter', 'commission', 'community',
            'complex', 'compute', 'conclude', 'conduct', 'consequent', 'construct', 'consume',
            'credit', 'culture', 'design', 'distinct', 'element', 'equate', 'evaluate', 'feature',
            'final', 'focus', 'impact', 'injure', 'institute', 'invest', 'item', 'journal', 'maintain',
            'normal', 'obtain', 'participate', 'perceive', 'positive', 'potential', 'previous', 'primary',
            'purchase', 'range', 'region', 'regulate', 'relevant', 'reside', 'resource', 'restrict',
            'secure', 'seek', 'select', 'site', 'strategy', 'survey', 'text', 'tradition', 'transfer'
        }
        return academic
    
    def _categorize_words(self, content_words: List) -> Dict:
        """
        Categorize words by frequency tier
        ZERO-PROTECTION: All percentages have safe division
        ENSURES percentages sum to 100% and no undefined values
        """
        # DEFENSIVE: check input
        if not content_words:
            return {
                "common_count": 0,
                "common_percentage": 0.0,
                "academic_count": 0,
                "academic_percentage": 0.0,
                "advanced_count": 0,
                "advanced_percentage": 0.0,
                "examples": {"academic": [], "advanced": []}
            }
        
        categories = {
            "common": [],
            "academic": [],
            "advanced": []
        }
        
        for token in content_words:
            lemma = token.lemma_.lower()
            
            if lemma in self.common_words:
                categories["common"].append(token.text)
            elif lemma in self.academic_words:
                categories["academic"].append(token.text)
            else:
                # Words not in common or academic lists are considered advanced
                # Filter: must be alpha and reasonable length
                if token.is_alpha and len(lemma) > 3:
                    categories["advanced"].append(token.text)
                else:
                    # If it doesn't meet criteria, count as common
                    categories["common"].append(token.text)
        
        # Calculate counts
        total = len(content_words)
        common_count = len(categories["common"])
        academic_count = len(categories["academic"])
        advanced_count = len(categories["advanced"])
        
        # ZERO-PROTECTION: Ensure safe division
        if total > 0:
            common_pct = (common_count / total) * 100.0
            academic_pct = (academic_count / total) * 100.0
            advanced_pct = (advanced_count / total) * 100.0
            
            # VALIDATION: Ensure they sum to ~100% (floating point tolerance)
            total_pct = common_pct + academic_pct + advanced_pct
            if abs(total_pct - 100.0) > 0.1:
                # Normalize to ensure they sum to 100
                factor = 100.0 / total_pct if total_pct > 0 else 1.0
                common_pct *= factor
                academic_pct *= factor
                advanced_pct *= factor
        else:
            common_pct = academic_pct = advanced_pct = 0.0
        
        # Return structured data with NO undefined values
        distribution = {
            "common_count": int(common_count),
            "common_percentage": round(float(common_pct), 1),
            "academic_count": int(academic_count),
            "academic_percentage": round(float(academic_pct), 1),
            "advanced_count": int(advanced_count),
            "advanced_percentage": round(float(advanced_pct), 1),
            "examples": {
                "academic": list(set(categories["academic"]))[:5],
                "advanced": list(set(categories["advanced"]))[:5]
            }
        }
        
        return distribution
    
    def _detect_sophisticated_usage(self, doc, content_words: List) -> Dict:
        """
        Detect sophisticated language usage patterns
        Returns dict with count and examples - NO undefined values
        """
        sophisticated_examples = []
        
        # Detect precise verbs (not generic like "go", "do", "make")
        generic_verbs = {'be', 'have', 'do', 'make', 'get', 'go', 'say', 'see', 'know', 'take', 'come'}
        for token in doc:
            if token.pos_ == "VERB" and token.lemma_.lower() not in generic_verbs:
                if len(token.text) > 4:  # Longer verbs tend to be more specific
                    sophisticated_examples.append(token.text)
        
        # Detect vivid adjectives (not generic like "good", "bad", "big")
        generic_adjectives = {'good', 'bad', 'big', 'small', 'new', 'old', 'high', 'low', 'great'}
        for token in doc:
            if token.pos_ == "ADJ" and token.lemma_.lower() not in generic_adjectives:
                sophisticated_examples.append(token.text)
        
        # Return limited unique examples
        unique_examples = list(set(sophisticated_examples))[:10]
        
        return {
            "count": int(len(unique_examples)),
            "examples": unique_examples
        }
    
    def _calculate_vocabulary_score(self, distribution: Dict, 
                                    lexical_diversity: float,
                                    sophisticated_usage: Dict) -> float:
        """
        Calculate overall vocabulary score (0-100)
        Balanced scoring to avoid inflation
        """
        score = 50.0  # Base score
        
        # Academic word usage (up to +20 points)
        academic_pct = distribution["academic_percentage"]
        if academic_pct > 20:
            score += 20
        elif academic_pct > 15:
            score += 16
        elif academic_pct > 10:
            score += 12
        elif academic_pct > 5:
            score += 8
        
        # Advanced word usage (up to +15 points, but conservative)
        advanced_pct = distribution["advanced_percentage"]
        # Be conservative - high advanced % may indicate errors
        if advanced_pct > 30:
            score += 5  # Too high, likely errors
        elif advanced_pct > 15 and advanced_pct <= 30:
            score += 15
        elif advanced_pct > 10:
            score += 12
        elif advanced_pct > 5:
            score += 8
        
        # Lexical diversity (up to +20 points)
        if lexical_diversity > 0.7:
            score += 20
        elif lexical_diversity > 0.6:
            score += 16
        elif lexical_diversity > 0.5:
            score += 12
        elif lexical_diversity > 0.4:
            score += 8
        
        # Sophisticated usage (up to +10 points)
        soph_count = sophisticated_usage.get("count", 0)
        if soph_count > 10:
            score += 10
        elif soph_count > 6:
            score += 7
        elif soph_count > 3:
            score += 4
        
        # Clamp between 0-100
        return max(0.0, min(100.0, score))
        
        return min(100, max(0, score))
    
    def _assess_vocabulary(self, score: float) -> str:
        """Assess vocabulary level"""
        if score >= 85:
            return "advanced"
        elif score >= 70:
            return "proficient"
        elif score >= 55:
            return "competent"
        else:
            return "developing"
