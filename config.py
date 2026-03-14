"""
Configuration File for AI Speech Evaluation System
Modify these settings to customize the application behavior
"""

# ===========================
# MODEL SETTINGS
# ===========================

# Whisper model size: "tiny", "base", "small", "medium", "large"
# Larger models are more accurate but slower and require more RAM
WHISPER_MODEL_SIZE = "base"

# spaCy model: "en_core_web_sm", "en_core_web_md", "en_core_web_lg"
SPACY_MODEL = "en_core_web_sm"

# ===========================
# SERVER SETTINGS
# ===========================

# Server host (0.0.0.0 allows external access, 127.0.0.1 is local only)
HOST = "0.0.0.0"

# Server port
PORT = 8000

# Enable auto-reload (useful for development)
RELOAD = False

# ===========================
# AUDIO PROCESSING
# ===========================

# Maximum audio duration in seconds (0 = no limit)
MAX_AUDIO_DURATION = 300  # 5 minutes

# Maximum file size in MB
MAX_FILE_SIZE_MB = 50

# Supported audio formats
ALLOWED_AUDIO_FORMATS = [".wav", ".mp3", ".m4a", ".ogg", ".webm"]

# ===========================
# ANALYSIS THRESHOLDS
# ===========================

# Grammar thresholds
GRAMMAR_ERROR_RATE_HIGH = 15.0
GRAMMAR_ERROR_RATE_MEDIUM = 8.0

# Filler word thresholds (per 100 words)
FILLER_FREQUENCY_HIGH = 5.0
FILLER_FREQUENCY_MEDIUM = 3.0

# Vocabulary thresholds
LEXICAL_DIVERSITY_LOW = 40.0
LEXICAL_DIVERSITY_MEDIUM = 60.0

# Sentence length thresholds (words)
SENTENCE_LENGTH_SHORT = 8.0
SENTENCE_LENGTH_LONG = 20.0

# Speaking rate thresholds (words per minute)
WORDS_PER_MINUTE_SLOW = 120
WORDS_PER_MINUTE_FAST = 160
WORDS_PER_MINUTE_IDEAL_MIN = 130
WORDS_PER_MINUTE_IDEAL_MAX = 150

# Repetition threshold
REPETITION_HIGH = 20.0

# ===========================
# SCORING WEIGHTS
# ===========================

# Default scoring weights (must sum to 1.0)
SCORING_WEIGHTS = {
    "grammar": 0.30,      # 30%
    "fluency": 0.20,      # 20%
    "vocabulary": 0.20,   # 20%
    "clarity": 0.15,      # 15%
    "confidence": 0.15    # 15%
}

# Speech-type-specific weight adjustments
SPEECH_TYPE_WEIGHTS = {
    "persuasive": {
        "confidence": 0.25,
        "clarity": 0.20,
        "grammar": 0.25,
        "vocabulary": 0.20,
        "fluency": 0.10
    },
    "informative": {
        "clarity": 0.25,
        "grammar": 0.30,
        "vocabulary": 0.20,
        "fluency": 0.15,
        "confidence": 0.10
    },
    "storytelling": {
        "fluency": 0.25,
        "vocabulary": 0.25,
        "grammar": 0.20,
        "clarity": 0.15,
        "confidence": 0.15
    }
}

# ===========================
# FILLER WORDS
# ===========================

# List of filler words to detect
FILLER_WORDS = {
    "um", "uh", "uhm", "umm", "er", "ah",
    "like", "you know", "basically", "actually",
    "literally", "kind of", "sort of",
    "i mean", "you see", "well", "so",
    "right", "okay", "ok"
}

# ===========================
# ADVANCED VOCABULARY
# ===========================

# Words considered "advanced" for scoring
ADVANCED_VOCABULARY = {
    "furthermore", "consequently", "nevertheless", "moreover", "therefore",
    "subsequently", "specifically", "particularly", "significantly", "considerably",
    "demonstrate", "illustrate", "emphasize", "establish", "facilitate",
    "implement", "analyze", "comprehensive", "substantial", "beneficial",
    "methodology", "paradigm", "infrastructure", "hypothesis", "empirical",
    "correlation", "fundamental", "innovative", "strategic", "optimize"
}

# ===========================
# FILE CLEANUP
# ===========================

# Delete uploaded files after processing
DELETE_AFTER_PROCESSING = True

# Time to keep files before deletion (seconds) - if not deleted immediately
FILE_RETENTION_SECONDS = 3600  # 1 hour

# ===========================
# LOGGING
# ===========================

# Enable detailed logging
DEBUG_MODE = True

# Log file path (None = console only)
LOG_FILE = None  # or "app.log"

# ===========================
# FEATURES
# ===========================

# Enable speech type classification
ENABLE_SPEECH_TYPE_CLASSIFICATION = True

# Enable ML-based features (requires more processing time)
ENABLE_ML_FEATURES = True

# Maximum number of issues to display in results
MAX_ISSUES_DISPLAY = 10

# ===========================
# UI CUSTOMIZATION
# ===========================

# Application title
APP_TITLE = "AI Speech Evaluation System"

# Application description
APP_DESCRIPTION = "Analyze your speech with AI-powered feedback"

# ===========================
# LLM SETTINGS (Hybrid Architecture v3.0)
# ===========================

import os
from dotenv import load_dotenv

# Load environment variables from .env file (if it exists)
load_dotenv()

# Enable/disable LLM analysis (Layer 2)
LLM_ENABLED = True

# LLM Provider: "openai", "anthropic", "groq", "none"
LLM_PROVIDER = "groq"  # Using Groq API

# LLM Model selection
LLM_MODELS = {
    "openai": "gpt-4o-mini",  # Cost-effective, fast
    "anthropic": "claude-3-haiku-20240307",
    "groq": "llama-3.3-70b-versatile"  # Llama 3.3 70B - Primary model
}

# Groq fallback model (if primary fails)
GROQ_FALLBACK_MODEL = "llama-3.1-8b-instant"  # Fast, reliable fallback

# LLM max tokens for response
LLM_MAX_TOKENS = 1500  # Sufficient for structured evaluation output

# API Key (load from environment variable for security)
LLM_API_KEY = os.getenv("GROQ_API_KEY")  # Set via: export GROQ_API_KEY=your_key

# LLM request timeouts
LLM_TIMEOUT = 15  # seconds
LLM_MAX_RETRIES = 2

# LLM temperature (0.0 = deterministic, 1.0 = creative)
LLM_TEMPERATURE = 0.3  # Balanced for structured evaluation

# ===========================
# FUSION WEIGHTS (Layer 3)
# ===========================

# How to combine deterministic (Layer 1) + LLM (Layer 2) scores
# Each domain has deterministic_weight + llm_weight = 1.0

FUSION_WEIGHTS = {
    "grammar": {
        "deterministic": 0.65,  # Rule-based grammar
        "llm": 0.35             # Semantic grammar
    },
    "vocabulary": {
        "deterministic": 0.75,  # Frequency + diversity
        "llm": 0.25             # Sophistication assessment
    },
    "clarity": {
        "deterministic": 0.40,  # Structural coherence
        "llm": 0.60             # Semantic coherence
    },
    "fluency": {
        "deterministic": 0.80,  # WPM, fillers
        "llm": 0.20             # Naturalness
    },
    "persuasiveness": {
        "deterministic": 0.30,  # Rhetorical devices
        "llm": 0.70             # Argument strength
    }
}

# Fallback weights when LLM is unavailable (100% deterministic)
FUSION_WEIGHTS_FALLBACK = {
    "grammar": {"deterministic": 1.0, "llm": 0.0},
    "vocabulary": {"deterministic": 1.0, "llm": 0.0},
    "clarity": {"deterministic": 1.0, "llm": 0.0},
    "fluency": {"deterministic": 1.0, "llm": 0.0},
    "persuasiveness": {"deterministic": 1.0, "llm": 0.0}
}

# ===========================
# DOMAIN WEIGHTS (Overall Score)
# ===========================

# How much each domain contributes to overall score
# Must sum to 1.0
# CALIBRATED: Based on linguistics research and evaluation best practices

DOMAIN_WEIGHTS = {
    "grammar": 0.30,        # 30% - Core linguistic competence
    "fluency": 0.20,        # 20% - Delivery quality
    "vocabulary": 0.20,     # 20% - Lexical sophistication
    "clarity": 0.15,        # 15% - Message coherence
    "confidence": 0.15,     # 15% - Speaker confidence (filler-based)
    "persuasiveness": 0.0   # 0% - Not included in core score (optional metric)
}

# ===========================
# GRADING SCALE
# ===========================
# STANDARDIZED: Consistent with academic grading conventions

GRADE_THRESHOLDS = {
    "A": 90,   # Excellent
    "B": 80,   # Good
    "C": 70,   # Satisfactory
    "D": 60,   # Passing
    "E": 0     # Failing
}

# ===========================
# NOTES
# ===========================

# To use these settings, import them in your modules:
# from config import WHISPER_MODEL_SIZE, GRAMMAR_ERROR_RATE_HIGH, etc.
