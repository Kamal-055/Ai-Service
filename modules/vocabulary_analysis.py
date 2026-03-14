"""
Vocabulary Analysis Module - Production Grade
Stable, transcript-agnostic, mathematically correct vocabulary analysis
Uses wordfreq for frequency-based classification
"""

from wordfreq import zipf_frequency
from typing import Dict


def analyze_vocabulary(text: str, nlp) -> Dict:
    """
    Analyze vocabulary sophistication using frequency-based classification
    
    Args:
        text: Cleaned transcript text
        nlp: Loaded spaCy model
        
    Returns:
        Dictionary with vocabulary metrics - NO undefined values
    """
    # DEFENSIVE: Handle empty/invalid input
    if not text or not isinstance(text, str) or not text.strip():
        return _return_safe_empty()
    
    try:
        doc = nlp(text)
    except Exception:
        return _return_safe_empty()
    
    # TOKENIZATION: Use ONLY spaCy tokens (STRICT RULE)
    content_words = [
        token.lemma_.lower()
        for token in doc
        if token.is_alpha
        and not token.is_stop
        and token.pos_ in {"NOUN", "VERB", "ADJ", "ADV"}
    ]
    
    # SAFE COUNTING
    total_content_words = len(content_words)
    
    # ZERO-PROTECTION: Return safe values if no content
    if total_content_words == 0:
        return _return_safe_empty()
    
    unique_content_words = len(set(content_words))
    
    # LEXICAL DIVERSITY: Safe division
    lexical_diversity = round(float(unique_content_words / total_content_words), 3)
    
    # WORD FREQUENCY CLASSIFICATION using wordfreq
    common_words = []
    academic_words = []
    advanced_words = []
    
    for word in content_words:
        freq = zipf_frequency(word, "en")
        
        # Classification thresholds (prevent unrealistic inflation)
        if freq >= 5.5:
            common_words.append(word)
        elif 4.5 <= freq < 5.5:
            academic_words.append(word)
        else:  # freq < 4.5
            advanced_words.append(word)
    
    # Count each category
    common_count = len(common_words)
    academic_count = len(academic_words)
    advanced_count = len(advanced_words)
    
    # PERCENTAGE CALCULATION with ZERO-PROTECTION
    common_pct = round((common_count / total_content_words) * 100, 1)
    academic_pct = round((academic_count / total_content_words) * 100, 1)
    advanced_pct = round((advanced_count / total_content_words) * 100, 1)
    
    # NORMALIZATION: Ensure percentages sum to ~100
    total_pct = common_pct + academic_pct + advanced_pct
    
    if abs(total_pct - 100.0) > 0.5:
        # Normalize proportionally
        if total_pct > 0:
            factor = 100.0 / total_pct
            common_pct = round(common_pct * factor, 1)
            academic_pct = round(academic_pct * factor, 1)
            advanced_pct = round(advanced_pct * factor, 1)
    
    # SOPHISTICATED WORD SAMPLE: Up to 10 unique advanced words
    unique_advanced = list(set(advanced_words))
    sample_sophisticated_words = unique_advanced[:10]
    
    # Join with separator (NEVER concatenate without separator)
    sophisticated_sample = ", ".join(sample_sophisticated_words)
    
    # Build result dictionary
    result = {
        "total_content_words": int(total_content_words),
        "unique_content_words": int(unique_content_words),
        "lexical_diversity": float(lexical_diversity),
        "common_count": int(common_count),
        "common_pct": float(common_pct),
        "academic_count": int(academic_count),
        "academic_pct": float(academic_pct),
        "advanced_count": int(advanced_count),
        "advanced_pct": float(advanced_pct),
        "sophisticated_sample": sophisticated_sample,
        "sample_sophisticated_words": sample_sophisticated_words
    }
    
    # VALIDATION CHECKS before returning
    try:
        assert result["total_content_words"] >= 0, "Invalid total_content_words"
        assert 0 <= result["lexical_diversity"] <= 1, "Invalid lexical_diversity"
        assert 0 <= result["common_pct"] <= 100, "Invalid common_pct"
        assert 0 <= result["academic_pct"] <= 100, "Invalid academic_pct"
        assert 0 <= result["advanced_pct"] <= 100, "Invalid advanced_pct"
    except AssertionError as e:
        raise ValueError(f"Vocabulary analysis validation failed: {str(e)}")
    
    return result


def _return_safe_empty() -> Dict:
    """Return safe empty result with no undefined values"""
    return {
        "total_content_words": 0,
        "unique_content_words": 0,
        "lexical_diversity": 0.0,
        "common_count": 0,
        "common_pct": 0.0,
        "academic_count": 0,
        "academic_pct": 0.0,
        "advanced_count": 0,
        "advanced_pct": 0.0,
        "sophisticated_sample": "",
        "sample_sophisticated_words": []
    }


def calculate_vocabulary_score(vocab_data: Dict) -> float:
    """
    Calculate vocabulary score (0-100) based on analysis data
    CALIBRATED: Multi-factor assessment with repetition penalty
    
    Factors:
    - Lexical diversity (40% weight)
    - Academic word usage (30% weight)
    - Advanced word usage (30% weight)
    - Repetition penalty applied for inflated scores
    
    Args:
        vocab_data: Dictionary from analyze_vocabulary()
        
    Returns:
        Float score between 0-100
    """
    # DEFENSIVE: Check input
    if not vocab_data or not isinstance(vocab_data, dict):
        return 50.0
    
    lexical_diversity = float(vocab_data.get("lexical_diversity", 0.0))
    academic_pct = float(vocab_data.get("academic_pct", 0.0))
    advanced_pct = float(vocab_data.get("advanced_pct", 0.0))
    
    # CALIBRATED FORMULA:
    # 1. Base score from lexical diversity (0.0-1.0 → 0-100 points)
    diversity_score = lexical_diversity * 100
    
    # 2. Academic word bonus (0-30% → 0-30 points max)
    academic_score = (academic_pct / 30.0) * 30 if academic_pct <= 30 else 30
    
    # 3. Advanced word bonus (0-20% → 0-30 points max)
    advanced_score = (advanced_pct / 20.0) * 30 if advanced_pct <= 20 else 30
    
    # Weighted combination (40%-30%-30%)
    vocab_score = (
        diversity_score * 0.40 +
        academic_score * 0.30 +
        advanced_score * 0.30
    )
    
    # Apply repetition penalty (low diversity with high scores = inflation)
    if lexical_diversity < 0.5 and vocab_score > 70:
        # Penalize inflated scores from low diversity
        vocab_score *= 0.85
    
    # Ensure within valid range
    vocab_score = max(0.0, min(100.0, vocab_score))
    
    return round(float(vocab_score), 1)
