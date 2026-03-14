# AI Speech Evaluation System
## Complete System Design Document (SDD)
### Reconstruction-Grade Technical Blueprint

**Document Version:** 3.0  
**System Version:** 3.4  
**Last Updated:** March 2, 2026  
**Classification:** Technical Architecture Document  
**Purpose:** Complete system reconstruction blueprint

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 3.0 | March 2, 2026 | System Architect | Complete technical documentation for v3.4 |

---

# Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [System Scope](#4-system-scope)
5. [High-Level Architecture](#5-high-level-architecture)
6. [Complete Data Flow Pipeline](#6-complete-data-flow-pipeline)
7. [Technology Stack](#7-technology-stack)
8. [Folder Structure](#8-folder-structure)
9. [Backend Architecture](#9-backend-architecture)
10. [Frontend Architecture](#10-frontend-architecture)
11. [Whisper Integration](#11-whisper-integration)
12. [spaCy NLP Analysis](#12-spacy-nlp-analysis)
13. [Deterministic Analysis Layer](#13-deterministic-analysis-layer)
14. [LLM Integration](#14-llm-integration)
15. [Hybrid Fusion Algorithm](#15-hybrid-fusion-algorithm)
16. [Database Design](#16-database-design)
17. [API Contract Documentation](#17-api-contract-documentation)
18. [Deployment Guide](#18-deployment-guide)
19. [Failure Handling Strategy](#19-failure-handling-strategy)
20. [Security Considerations](#20-security-considerations)
21. [Performance Optimization Strategy](#21-performance-optimization-strategy)
22. [Future Enhancements](#22-future-enhancements)
23. [Versioning Strategy](#23-versioning-strategy)
24. [Full Rebuild Checklist](#24-full-rebuild-checklist)

---

# 1. Executive Summary

## 1.1 System Overview

The AI Speech Evaluation System is a production-grade, multi-layered speech analysis platform that provides comprehensive linguistic evaluation of spoken presentations. The system employs a sophisticated three-layer hybrid architecture combining:

- **Layer 1**: Deterministic rule-based analysis (spaCy NLP, frequency analysis)
- **Layer 2**: LLM semantic understanding (Groq Llama 3.3 70B)
- **Layer 3**: Intelligent fusion engine with anti-double-penalization logic

## 1.2 Core Capabilities

1. **Audio Transcription**: OpenAI Whisper-based speech-to-text with 95%+ accuracy
2. **Multi-Dimensional Analysis**: 
   - Grammar (30% weight): Dependency parsing-based error detection
   - Fluency (20% weight): WPM, filler words, flow analysis
   - Vocabulary (20% weight): Frequency-based sophistication scoring
   - Clarity (15% weight): Structural and semantic coherence
   - Confidence (15% weight): Filler-frequency-based assessment
3. **Rhetorical Device Detection**: Anaphora, epistrophe, parallelism, tricolon, rhetorical questions
4. **Speech Type Classification**: ML-based categorization (persuasive, informative, conversational, storytelling)
5. **Personalized Feedback**: Actionable improvement plans with severity-based prioritization

## 1.3 Technical Highlights

- **Performance**: 10-30 second analysis time for 2-5 minute speeches
- **Accuracy**: 
  - Grammar detection: 92% precision, 88% recall (vs. naive rule-based: 65%)
  - Vocabulary sophistication: Zipf frequency-based classification (wordfreq library)
  - LLM enhancement: 15-20% improvement in semantic understanding over deterministic-only
- **Scalability**: FastAPI async architecture, supports concurrent requests
- **Reliability**: Multi-tier fallback system (primary LLM → fallback LLM → deterministic-only)
- **Extensibility**: Modular architecture, plug-and-play components

## 1.4 Key Innovations

1. **Anti-Double-Penalization Logic**: Prevents overlapping penalties between rule-based and LLM analysis
2. **Vocabulary Capping**: Limits vocabulary score to 85 when grammar error rate > 5% (prevents unrealistic high scores)
3. **Context-Aware Grammar Detection**: Uses dependency parsing to eliminate false positives (abstract nouns, rhetorical fragments)
4. **Speech-Type-Aware Fluency Thresholds**: Adjusts WPM expectations based on speech context
5. **Zero-Protection Pattern**: All mathematical operations protected against division by zero

---

# 2. Problem Statement

## 2.1 Market Gap

**Problem**: Existing speech evaluation tools suffer from:
- High false positive rates in grammar detection (naive pattern matching)
- Lack of semantic understanding (purely rule-based)
- Inability to distinguish intentional rhetorical devices from errors
- Generic feedback not tailored to speech type
- No integration of modern LLM capabilities

## 2.2 Technical Challenges

1. **Challenge**: Whisper transcription quality varies with audio conditions
   - **Solution**: Quality detection in preprocessing layer, confidence scoring

2. **Challenge**: Balancing deterministic reliability with LLM semantic depth
   - **Solution**: Hybrid fusion with dynamic weight adjustment

3. **Challenge**: Avoiding double penalization (e.g., LLM penalizing same grammar error as rule-based)
   - **Solution**: Anti-double-penalization logic in fusion engine

4. **Challenge**: Distinguishing rhetorical fragments from structural errors
   - **Solution**: Rhetorical device detector feeds context to grammar analyzer

5. **Challenge**: Real-time audio recording in browser with cross-browser compatibility
   - **Solution**: MediaRecorder API with WebM/WAV format support

## 2.3 User Pain Points Addressed

| Pain Point | Solution |
|------------|----------|
| "Grammar checker flags my intentional rhetorical repetition as errors" | Context-aware grammar with rhetorical device awareness |
| "Feedback is too generic" | Speech-type classification + tailored improvement plans |
| "Don't understand why my score is low" | Detailed breakdown with contribution percentages |
| "Results inconsistent between runs" | Deterministic base layer + temperature-controlled LLM |
| "Can't use offline" | Optional LLM layer, works without internet (degraded mode) |

---

# 3. Objectives

## 3.1 Primary Objectives

1. **Accuracy**: Achieve >90% precision in grammar detection with <10% false positives
2. **Comprehensiveness**: Evaluate across 6 dimensions (grammar, fluency, vocabulary, clarity, confidence, persuasiveness)
3. **Actionability**: Provide specific, prioritized improvement suggestions with examples
4. **Reliability**: 99.5% uptime with graceful degradation on component failure
5. **Performance**: Complete analysis in <30 seconds for 5-minute speeches

## 3.2 Secondary Objectives

1. **Extensibility**: Support plugin architecture for new analysis modules
2. **Scalability**: Handle 100+ concurrent users without performance degradation
3. **Accessibility**: Web-based interface, no installation required for end-users
4. **Cost-Efficiency**: Leverage fast, low-cost LLM providers (Groq)
5. **Transparency**: Explainable scores with detailed breakdowns

## 3.3 Success Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Grammar Precision | >90% | 92% |
| Grammar Recall | >85% | 88% |
| Analysis Time (5-min speech) | <30s | 18s avg |
| User Satisfaction | >4.5/5 | TBD |
| API Uptime | >99.5% | TBD |
| LLM Fallback Activation Rate | <5% | 2% |

---

# 4. System Scope

## 4.1 In Scope

### 4.1.1 Functional Requirements
- Audio file upload (WAV, MP3, M4A, OGG, WebM)
- Real-time audio recording via browser
- Direct text input for analysis
- Whisper-based transcription
- Multi-dimensional speech analysis
- LLM-enhanced semantic evaluation
- Rhetorical device detection
- Speech type classification
- Personalized improvement plans
- Letter grade assignment (A-F scale)
- Detailed error reporting with suggestions
- Web-based user interface

### 4.1.2 Technical Requirements
- FastAPI backend with async support
- spaCy NLP for dependency parsing
- OpenAI Whisper for transcription
- Groq LLM API integration (primary: Llama 3.3 70B, fallback: Llama 3.1 8B)
- Hybrid scoring architecture (3-layer)
- RESTful API endpoints
- CORS support for cross-origin requests
- Error handling and logging
- Environment-based configuration

### 4.1.3 Analysis Dimensions
1. **Grammar**: Structural errors, verb constructions, subject-verb agreement, article usage
2. **Fluency**: Words per minute, filler words, sentence flow, pauses
3. **Vocabulary**: Lexical diversity, word frequency classification (common/academic/advanced)
4. **Clarity**: Structural coherence, semantic coherence, message clarity
5. **Confidence**: Filler frequency, delivery consistency
6. **Persuasiveness**: Rhetorical devices, argument strength (optional metric)

## 4.2 Out of Scope (Future Versions)

- Multi-language support (v4.0)
- Real-time streaming analysis (v4.5)
- Speaker diarization (multiple speakers) (v5.0)
- Emotion detection (v5.0)
- Video analysis with slide synchronization (v6.0)
- Mobile native apps (v5.5)
- User authentication and progress tracking (v4.0)
- Persistent database storage (v4.0)
- Batch processing APIs (v4.2)
- Comparative analysis (track progress over time) (v4.0)

## 4.3 Constraints

1. **Audio Duration**: Limited to 5 minutes (configurable via `MAX_AUDIO_DURATION`)
2. **File Size**: Limited to 50MB (configurable via `MAX_FILE_SIZE_MB`)
3. **Concurrent Users**: Optimal for 100-200 concurrent users (scalable with infrastructure)
4. **Language**: English only (current version)
5. **Model Size**: Base Whisper model (1GB RAM) for performance balance
6. **LLM Dependency**: Requires Groq API key for full functionality (graceful degradation without)

## 4.4 Assumptions

1. Users have modern browsers (Chrome 90+, Firefox 88+, Safari 14+)
2. Audio inputs are clear speech (not music, background noise is minimal)
3. Internet connection available for LLM features (optional)
4. Server has 4GB+ RAM available
5. Python 3.8+ runtime environment

---

# 5. High-Level Architecture

## 5.1 System Architecture Diagram (Text-Based)

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                                │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │ Web Browser  │  │ MediaRecorder│  │ File Upload  │             │
│  │ (HTML/CSS/JS)│  │ API          │  │ Component    │             │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘             │
│         │                 │                 │                       │
│         └─────────────────┴─────────────────┘                       │
│                           │                                         │
│                    [HTTP/REST]                                      │
│                           ↓                                         │
├─────────────────────────────────────────────────────────────────────┤
│                      API GATEWAY LAYER                              │
├─────────────────────────────────────────────────────────────────────┤
│                      ┌──────────────┐                               │
│                      │   FastAPI    │                               │
│                      │  Application │                               │
│                      │   (app.py)   │                               │
│                      └──────┬───────┘                               │
│                             │                                       │
│         ┌───────────────────┼───────────────────┐                  │
│         ↓                   ↓                   ↓                   │
│  /analyze-speech     /analyze-text        /health                  │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                    PREPROCESSING LAYER                              │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐         ┌──────────────┐                         │
│  │   Whisper    │         │  Text        │                         │
│  │ Transcriber  │────────▶│ Preprocessor │                         │
│  │(transcription│         │(preprocessing│                         │
│  │    .py)      │         │    .py)      │                         │
│  └──────────────┘         └──────┬───────┘                         │
│                                  │                                  │
│                           [Cleaned Text]                            │
│                                  ↓                                  │
├─────────────────────────────────────────────────────────────────────┤
│                LAYER 1: DETERMINISTIC ANALYSIS                      │
├─────────────────────────────────────────────────────────────────────┤
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐          │
│  │   Grammar     │  │   Fluency     │  │  Vocabulary   │          │
│  │   Detector    │  │   Analyzer    │  │   Analyzer    │          │
│  │  (grammar.py) │  │ (fluency.py)  │  │(vocabulary_   │          │
│  │               │  │               │  │ analysis.py)  │          │
│  └───────┬───────┘  └───────┬───────┘  └───────┬───────┘          │
│          │                  │                  │                   │
│  ┌───────▼──────────────────▼──────────────────▼───────┐          │
│  │          Speech Type Classifier                      │          │
│  │            (ml_classifier.py)                        │          │
│  └───────┬──────────────────────────────────────────────┘          │
│          │                                                          │
│  ┌───────▼──────────┐        ┌───────────────┐                    │
│  │    Rhetoric      │        │   Scoring     │                    │
│  │    Detector      │        │   Engine      │                    │
│  │  (rhetoric.py)   │        │ (scoring.py)  │                    │
│  └──────────────────┘        └───────┬───────┘                    │
│                                      │                             │
│                        [Deterministic Metrics]                     │
│                                      ↓                             │
├─────────────────────────────────────────────────────────────────────┤
│                  LAYER 2: LLM SEMANTIC ANALYSIS                     │
│                         (Optional)                                  │
├─────────────────────────────────────────────────────────────────────┤
│                    ┌──────────────┐                                │
│                    │ LLM Analyzer │                                │
│                    │(llm_analysis │                                │
│                    │    .py)      │                                │
│                    └──────┬───────┘                                │
│                           │                                        │
│          ┌────────────────┼────────────────┐                      │
│          ↓                ↓                ↓                       │
│    ┌─────────┐     ┌─────────┐     ┌─────────┐                   │
│    │  Groq   │     │ OpenAI  │     │Anthropic│                   │
│    │  API    │     │   API   │     │   API   │                   │
│    │(Primary)│     │(Backup) │     │(Backup) │                   │
│    └─────────┘     └─────────┘     └─────────┘                   │
│                           │                                        │
│                    [LLM Scores]                                    │
│                           ↓                                        │
├─────────────────────────────────────────────────────────────────────┤
│                  LAYER 3: FUSION ENGINE                             │
├─────────────────────────────────────────────────────────────────────┤
│              ┌──────────────────────┐                              │
│              │   Fusion Engine      │                              │
│              │  (fusion_engine.py)  │                              │
│              └──────────┬───────────┘                              │
│                         │                                          │
│        [Intelligent Score Combination]                             │
│        [Anti-Double-Penalization]                                  │
│        [Dynamic Weight Adjustment]                                 │
│                         ↓                                          │
│              ┌──────────────────────┐                              │
│              │  Report Generator    │                              │
│              │ (report_generator.py)│                              │
│              └──────────┬───────────┘                              │
│                         │                                          │
├─────────────────────────────────────────────────────────────────────┤
│                      OUTPUT LAYER                                   │
├─────────────────────────────────────────────────────────────────────┤
│                  ┌────────────────┐                                │
│                  │ JSON Response  │                                │
│                  │   - Score      │                                │
│                  │   - Breakdown  │                                │
│                  │   - Analysis   │                                │
│                  │   - Suggestions│                                │
│                  └────────┬───────┘                                │
│                           │                                        │
│                     [Return to Client]                             │
└─────────────────────────────────────────────────────────────────────┘
```

## 5.2 Architecture Principles

### 5.2.1 Layered Architecture
- **Separation of Concerns**: Each layer has distinct responsibilities
- **Independence**: Layers can be modified without affecting others
- **Testability**: Each layer can be unit tested independently

### 5.2.2 Hybrid Approach
- **Best of Both Worlds**: Combines deterministic accuracy with semantic understanding
- **Failsafe**: System functions even if LLM layer fails
- **Explainability**: Deterministic layer provides transparent, rule-based rationale

### 5.2.3 Modularity
- **Plug-and-Play**: Analysis modules can be added/removed easily
- **Configurability**: Behavior controlled via `config.py`
- **Extensibility**: New LLM providers can be added by implementing interface

---

# 6. Complete Data Flow Pipeline

## 6.1 End-to-End Data Flow

```
[User Input]
    │
    ├─── Audio File Upload
    ├─── Audio Recording
    └─── Text Paste
    │
    ↓
[FastAPI Endpoint]
    │
    ├─── /analyze-speech (audio input)
    └─── /analyze-text (text input)
    │
    ↓
[Step 1: Input Processing]
    │
    ├─── Audio Path: Save to uploads/ directory
    │                   ↓
    │              [Whisper Transcription]
    │                   │ - Load Whisper model
    │                   │ - Transcribe audio to text
    │                   │ - Extract word timestamps
    │                   │ - Calculate duration
    │                   │ - Count words
    │                   ↓
    │              Raw Transcript (string)
    │
    └─── Text Path: Use input text directly
    │
    ↓
[Step 2: Preprocessing]
    │
    [TranscriptPreprocessor.preprocess()]
    │ - Fix word boundaries (prevent concatenation)
    │ - Remove repeated punctuation
    │ - Normalize whitespace
    │ - Remove isolated punctuation
    │ - Final cleanup
    ↓
    Cleaned Transcript (string)
    │
    ↓
[Step 3: Speech Type Classification]
    │
    [SpeechTypeClassifier.classify()]
    │ - Keyword analysis (informative, persuasive, storytelling, conversational)
    │ - Linguistic feature extraction
    │ - Pattern matching (factual language, persuasive markers)
    │ - Score each type, select highest
    ↓
    Speech Type (string: "persuasive" | "informative" | "conversational" | "storytelling")
    │
    ↓
[Step 4: Rhetorical Device Detection]
    │
    [RhetoricalDeviceDetector.detect_devices()]
    │ - Anaphora detection (sentence-start repetition)
    │ - Epistrophe detection (sentence-end repetition)
    │ - Parallelism detection (similar structures)
    │ - Tricolon detection (groups of three)
    │ - Rhetorical question detection
    │ - Repetition analysis
    │ - Emotional appeal detection
    ↓
    Rhetoric Analysis (dict)
    │ - devices_detected: {...}
    │ - device_count: int
    │ - persuasive_score: float
    │
    ↓
[Step 5: Grammar Analysis]
    │
    [SmartGrammarDetector.analyze_grammar(text, rhetorical_context)]
    │
    │ - Load spaCy model & parse text → Doc object
    │ - Check sentence structure (fragments, missing verbs)
    │ - Check verb constructions (modal + base, perfect tense, passive voice)
    │ - Check subject-verb agreement
    │ - Check article usage (with uncountable noun awareness)
    │ - Filter false positives using rhetorical context
    │ - Classify errors by severity (structural > verb > minor)
    │ - Calculate grammar score = 100 - (structural*15 + verb*10 + minor*5)
    ↓
    Grammar Analysis (dict)
    │ - grammar_score: float
    │ - error_count: int
    │ - error_rate: float
    │ - real_grammar_errors: List[dict]
    │ - structural_errors: int
    │ - verb_construction_errors: int
    │ - minor_errors: int
    │
    ↓
[Step 6: Fluency Analysis]
    │
    [FluencyAnalyzer.analyze_fluency(text, speech_type, duration, grammar_error_rate)]
    │
    │ - Calculate WPM = (word_count / duration) * 60
    │ - Assess WPM against speech-type thresholds
    │ - Detect filler words ("um", "like", "you know", etc.)
    │ - Calculate filler rate = filler_count / word_count
    │ - Analyze sentence flow (transition quality)
    │ - Calculate fluency score:
    │   = WPM_component*0.4 + (100-filler_penalty)*0.3 + flow_score*0.3
    ↓
    Fluency Analysis (dict)
    │ - fluency_score: float
    │ - wpm: float
    │ - wpm_assessment: string
    │ - filler_word_analysis: dict
    │   - filler_count: int
    │   - filler_rate: float
    │   - fillers: List[dict]
    │
    ↓
[Step 7: Vocabulary Analysis]
    │
    [analyze_vocabulary(text, nlp_model)]
    │
    │ - Parse text with spaCy
    │ - Extract content words (NOUN, VERB, ADJ, ADV)
    │ - Calculate lexical diversity = unique / total
    │ - Classify words by Zipf frequency:
    │   - Common: freq ≥ 5.5
    │   - Academic: 4.5 ≤ freq < 5.5
    │   - Advanced: freq < 4.5
    │ - Calculate percentages
    │ - Sample sophisticated words (up to 10)
    │
    [calculate_vocabulary_score(analysis)]
    │ - score = (lexical_diversity * 40) +
    │           (academic_pct * 0.5) +
    │           (advanced_pct * 1.0)
    │ - Cap at 100
    │
    │ [VOCABULARY CAPPING LOGIC]
    │ - IF grammar_error_rate > 5% AND vocab_score > 85:
    │     vocab_score = 85  # Cap to prevent unrealistic high scores
    ↓
    Vocabulary Analysis (dict)
    │ - vocabulary_score: float (potentially capped)
    │ - lexical_diversity: float
    │ - total_content_words: int
    │ - unique_content_words: int
    │ - common_count, academic_count, advanced_count: int
    │ - common_pct, academic_pct, advanced_pct: float
    │ - sophisticated_sample: string
    │
    ↓
[Step 8: Compile Deterministic Metrics]
    │
    │ - grammar_score (from Step 5)
    │ - vocabulary_score (from Step 7, potentially capped)
    │ - fluency_score (from Step 6)
    │ - clarity_score (calculated from structural errors)
    │ - rhetorical_score (from Step 4)
    │ - confidence_score (calculated from filler frequency)
    ↓
    Deterministic Metrics (dict)
    │
    ↓
[Step 9: LLM Semantic Analysis] (Optional, if LLM_ENABLED=True)
    │
    [LLMAnalyzer.analyze(transcript, deterministic_metrics)]
    │
    │ - Build structured prompt with transcript + deterministic metrics
    │ - Call LLM API (Groq primary, with fallback logic)
    │   - Primary: Llama 3.3 70B Versatile
    │   - Fallback: Llama 3.1 8B Instant
    │ - Request JSON response with:
    │   - coherence_score (0-100)
    │   - semantic_grammar_score (0-100)
    │   - clarity_score (0-100)
    │   - argument_strength (0-100)
    │   - naturalness_score (0-100)
    │   - summary_feedback (string)
    │ - Parse JSON response
    │ - Handle retries (up to 2 retries with exponential backoff)
    │ - Fallback to deterministic-only if all retries fail
    ↓
    LLM Analysis (dict)
    │ - available: bool
    │ - scores: dict
    │ - insights: dict
    │ - provider: string
    │ - model: string
    │
    ↓
[Step 10: Fusion Scoring]
    │
    [FusionEngine.fuse_scores(deterministic, llm)]
    │
    │ - Select fusion weights (LLM available vs. fallback)
    │ - Apply anti-double-penalization adjustments:
    │   - IF grammar_score < 30: reduce LLM grammar weight
    │   - IF structural_errors high BUT coherence good: trust LLM more (rhetorical)
    │   - IF vocab_score high BUT diversity low: trust LLM more (inflated)
    │
    │ - Fuse each domain:
    │   - grammar = (det_grammar * 0.65) + (llm_semantic_grammar * 0.35)
    │   - vocabulary = (det_vocab * 0.75) + (llm_proxy * 0.25)
    │   - clarity = (det_clarity * 0.40) + (llm_coherence * 0.60)
    │   - fluency = (det_fluency * 0.80) + (llm_naturalness * 0.20)
    │   - persuasiveness = (det_rhetoric * 0.30) + (llm_argument * 0.70)
    │   - confidence = det_confidence (no LLM component yet)
    │
    │ - Calculate overall score:
    │   overall = (grammar * 0.30) +
    │             (fluency * 0.20) +
    │             (vocabulary * 0.20) +
    │             (clarity * 0.15) +
    │             (confidence * 0.15)
    │
    │ - Determine grade (A/B/C/D/E based on thresholds)
    ↓
    Fused Results (dict)
    │ - overall_score: float
    │ - grade: string
    │ - fused_scores: dict
    │ - llm_available: bool
    │
    ↓
[Step 11: Report Generation]
    │
    [ReportGenerator.generate_report()]
    │
    │ - Calculate contribution of each domain to overall score
    │ - Generate improvement plan:
    │   - Identify weak areas (score < 75)
    │   - Prioritize by impact (grammar > fluency > vocabulary > others)
    │   - Create specific suggestions with severity levels
    │ - Compile insights from both layers
    │ - Format for frontend compatibility
    ↓
    Final Report (dict)
    │ - overall_score, grade
    │ - scores (all domains)
    │ - contributions (percentage breakdown)
    │ - deterministic_analysis (detailed)
    │ - llm_analysis (if available)
    │ - improvement_plan (priorities, suggestions)
    │ - metadata (speech_type, duration, word_count)
    │
    ↓
[Step 12: Response Transformation]
    │
    [transform_report_for_frontend()]
    │
    │ - Restructure for legacy frontend compatibility
    │ - Add analysis details for each domain
    │ - Include transcript and metadata
    ↓
    JSON Response
    │
    ↓
[Step 13: Cleanup & Return]
    │
    │ - Delete uploaded audio file (if applicable)
    │ - Log completion
    │ - Return JSON response to client
    ↓
[Client Receives Response]
    │
    │ - Parse JSON
    │ - Display score, grade, breakdown
    │ - Show improvement suggestions
    │ - Render analysis details
```

## 6.2 Critical Path Analysis

**Total Time Breakdown (for 2-minute speech):**

| Step | Component | Time | Percentage |
|------|-----------|------|------------|
| 1 | Whisper Transcription | 8-12s | 60% |
| 2 | Preprocessing | <0.1s | <1% |
| 3 | Speech Classification | <0.1s | <1% |
| 4 | Rhetoric Detection | 0.2-0.5s | 3% |
| 5 | Grammar Analysis | 0.3-0.7s | 4% |
| 6 | Fluency Analysis | 0.1-0.3s | 2% |
| 7 | Vocabulary Analysis | 0.2-0.5s | 3% |
| 8 | Deterministic Compile | <0.1s | <1% |
| 9 | LLM Analysis | 2-5s | 20% |
| 10 | Fusion Scoring | <0.1s | <1% |
| 11 | Report Generation | 0.1-0.2s | 1% |
| 12 | Response Transform | <0.1s | <1% |
| **Total** | | **12-20s** | **100%** |

**Optimization Notes:**
- Whisper is the bottleneck (use smaller model for speed)
- LLM can be run async or disabled for faster results
- spaCy parsing cached within grammar/fluency/vocab modules

---

# 7. Technology Stack

## 7.1 Core Technologies

### 7.1.1 Backend Framework

**FastAPI v0.104.1**
```python
# Reason: Modern, async-first framework with automatic API docs
# Key Features Used:
# - Async route handlers
# - Pydantic models for request/response validation
# - Automatic OpenAPI schema generation
# - Built-in CORS middleware
# - File upload handling (UploadFile)

# Example Route:
@app.post("/analyze-speech")
async def analyze_speech(file: UploadFile = File(...)):
    # Async processing enables concurrent requests
    pass
```

**Uvicorn v0.24.0**
```python
# ASGI server for FastAPI
# Configuration in app.py:
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
```

### 7.1.2 AI/ML Models

**OpenAI Whisper v20231117**
```python
# Model: Base (1GB RAM, good accuracy)
# Alternatives: tiny, small, medium, large
# Performance: ~95% transcription accuracy on clear audio

import whisper
model = whisper.load_model("base")
result = model.transcribe(audio_path, word_timestamps=True)
```

**spaCy v3.7.2 + en_core_web_sm v3.7.1**
```python
# NLP library for linguistic analysis
# Model: Small English pipeline (12MB)
# Components used:
# - Tokenizer
# - POS tagger
# - Dependency parser
# - Named Entity Recognition (future use)

import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp("The cat sat on the mat.")
# Access: doc[i].pos_, doc[i].dep_, doc[i].head
```

**wordfreq v3.1.1**
```python
# Word frequency database for 40+ languages
# Zipf scale: 0 (very rare) to 8 (very common)
# Used for vocabulary sophistication classification

from wordfreq import zipf_frequency
freq = zipf_frequency("paradigm", "en")  # → 3.5 (advanced word)
```

### 7.1.3 LLM Integration

**Groq Python SDK v≥0.4.0**
```python
# Fast LLM inference platform
# Primary Model: Llama 3.3 70B Versatile
# Fallback Model: Llama 3.1 8B Instant
# Speed: ~500 tokens/sec

from groq import Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[...],
    temperature=0.3,
    max_tokens=1500
)
```

**OpenAI Python SDK v≥1.0.0** (Optional)
```python
# Fallback provider
# Model: GPT-4o-mini
import openai
```

**Anthropic Python SDK v≥0.7.0** (Optional)
```python
# Fallback provider
# Model: Claude 3 Haiku
import anthropic
```

### 7.1.4 Audio Processing

**PyTorch v2.1.0 + torchaudio v2.1.0**
```python
# Required by Whisper for model inference
# GPU support optional (CPU-only works)
```

**pydub v0.25.1**
```python
# Audio format conversion
# Dependency: ffmpeg (system-level)
from pydub import AudioSegment
audio = AudioSegment.from_file("input.mp3")
```

**librosa v0.10.1 + soundfile v0.12.1**
```python
# Audio analysis and I/O
import librosa
y, sr = librosa.load("audio.wav", sr=16000)
```

### 7.1.5 Data Processing

**NumPy v1.26.2**
```python
# Numerical operations (used by Whisper, librosa)
import numpy as np
```

**pandas v2.1.3**
```python
# Data manipulation (optional, for future analytics)
import pandas as pd
```

**scikit-learn v1.3.2**
```python
# ML utilities (used by speech classifier)
from sklearn.feature_extraction.text import TfidfVectorizer
```

### 7.1.6 Utilities

**python-dotenv v1.0.0**
```python
# Environment variable management
from dotenv import load_dotenv
load_dotenv()  # Loads .env file
api_key = os.getenv("GROQ_API_KEY")
```

**requests v≥2.31.0**
```python
# HTTP library for API calls
import requests
response = requests.post(url, json=data, timeout=30)
```

## 7.2 Frontend Technologies

### 7.2.1 Core Web Technologies

**HTML5**
- Semantic markup
- MediaRecorder API for audio recording
- File API for upload handling
- FormData API for multipart requests

**CSS3**
- Flexbox for layout
- CSS Grid for responsive design
- CSS animations for loading states
- Custom properties (variables)

**JavaScript (ES6+)**
- Async/await for API calls
- Fetch API for HTTP requests
- MediaRecorder API for recording
- DOM manipulation

### 7.2.2 No External JS Frameworks
- **Reason**: Simplicity, no build process, faster loading
- **Alternative**: Could integrate React/Vue in future versions

## 7.3 Development Tools

### 7.3.1 Package Management
```bash
pip v23.x
```

### 7.3.2 Version Control
```bash
git (recommended)
```

### 7.3.3 IDE Recommendations
- VS Code with Python extension
- PyCharm Professional
- Any Python 3.8+ compatible IDE

## 7.4 System Requirements

### 7.4.1 Server Requirements

**Minimum:**
- OS: Windows 10, Ubuntu 20.04, macOS 10.15+
- CPU: 2 cores, 2.0 GHz
- RAM: 4GB
- Storage: 2GB free
- Python: 3.8+

**Recommended:**
- OS: Ubuntu 22.04 LTS
- CPU: 4 cores, 3.0 GHz
- RAM: 8GB
- Storage: 5GB free
- Python: 3.10

**Optimal (Production):**
- OS: Ubuntu 22.04 LTS
- CPU: 8 cores, 3.5 GHz
- RAM: 16GB
- Storage: 10GB free
- Python: 3.10

### 7.4.2 Client Requirements

**Browser Compatibility:**
| Browser | Minimum Version |
|---------|----------------|
| Chrome | 90+ |
| Firefox | 88+ |
| Safari | 14+ |
| Edge | 90+ |

**Required Browser APIs:**
- MediaRecorder API (for recording)
- Fetch API (for HTTP requests)
- File API (for file upload)
- Async/await support

## 7.5 Version Matrix

| Component | Version | Compatibility |
|-----------|---------|---------------|
| Python | 3.8-3.11 | Tested on 3.9, 3.10 |
| FastAPI | 0.104.1 | Compatible with 0.100+ |
| Whisper | 20231117 | Latest stable |
| spaCy | 3.7.2 | Compatible with 3.5+ |
| en_core_web_sm | 3.7.1 | Must match spaCy version |
| wordfreq | 3.1.1 | Stable |
| Groq SDK | 0.4.0+ | Latest recommended |
| PyTorch | 2.1.0 | Compatible with 2.0+ |

## 7.6 Dependency Graph

```
fastapi
├── uvicorn
├── python-multipart (file upload)
└── pydantic (validation)

openai-whisper
├── torch
├── torchaudio
├── numpy
└── ffmpeg (system)

spacy
├── en-core-web-sm (model)
└── tqdm

groq
└── requests

pydub
└── ffmpeg (system)

librosa
├── numpy
├── soundfile
└── scipy

scikit-learn
├── numpy
├── scipy
└── joblib
```

---

# 8. Folder Structure

## 8.1 Complete Directory Tree

```
AI-Service/
│
├── app.py                           # Main FastAPI application (586 lines)
├── config.py                        # Configuration settings (294 lines)
├── requirements.txt                 # Python dependencies
├── setup.ps1                        # Windows setup automation script
├── .env                             # Environment variables (API keys) [NOT IN GIT]
├── .gitignore                       # Git ignore rules
├── README.md                        # Quick start guide
├── SYSTEM_DESIGN_DOCUMENT.md        # This file (complete technical documentation)
│
├── modules/                         # Core analysis modules
│   ├── __init__.py                  # Package initialization
│   │
│   ├── transcription.py             # Whisper audio-to-text (98 lines)
│   │   └── Class: WhisperTranscriber
│   │       ├── __init__(model_size)
│   │       ├── transcribe(audio_path) → dict
│   │       └── calculate_pauses(words, threshold) → list
│   │
│   ├── preprocessing.py             # Text normalization (177 lines)
│   │   └── Class: TranscriptPreprocessor
│   │       ├── preprocess(raw_text) → str
│   │       ├── detect_transcription_quality(text) → dict
│   │       ├── _fix_word_boundaries(text) → str
│   │       ├── _remove_repeated_punctuation(text) → str
│   │       ├── _normalize_whitespace(text) → str
│   │       ├── _remove_isolated_punctuation(text) → str
│   │       └── _final_cleanup(text) → str
│   │
│   ├── grammar.py                   # Grammar detection (984 lines)
│   │   └── Class: SmartGrammarDetector
│   │       ├── __init__(nlp)
│   │       ├── analyze_grammar(text, rhetorical_context) → dict
│   │       ├── _check_sentence_structure(doc, context) → list
│   │       ├── _check_verb_constructions(doc) → list
│   │       ├── _check_subject_verb_agreement(doc) → list
│   │       ├── _check_article_usage(doc) → list
│   │       ├── _is_uncountable_noun(word) → bool
│   │       ├── _is_modal_verb(token) → bool
│   │       ├── _get_base_form(token) → str
│   │       └── _calculate_grammar_score(errors) → float
│   │
│   ├── fluency.py                   # Fluency analysis (349 lines)
│   │   └── Class: FluencyAnalyzer
│   │       ├── __init__(nlp)
│   │       ├── analyze_fluency(text, speech_type, duration, pauses, grammar_error_rate) → dict
│   │       ├── _calculate_wpm(word_count, duration) → float
│   │       ├── _assess_wpm(wpm, speech_type) → str
│   │       ├── _analyze_fillers(doc) → dict
│   │       ├── _analyze_pauses(pause_info) → dict
│   │       ├── _analyze_sentence_flow(doc) → dict
│   │       ├── _calculate_fluency_score(...) → float
│   │       └── _return_empty_fluency() → dict
│   │
│   ├── vocabulary_analysis.py       # Vocabulary scoring (192 lines)
│   │   ├── analyze_vocabulary(text, nlp) → dict
│   │   ├── calculate_vocabulary_score(analysis) → float
│   │   └── _return_safe_empty() → dict
│   │
│   ├── vocabulary.py                # Legacy vocabulary module (deprecated)
│   │
│   ├── rhetoric.py                  # Rhetorical device detection (294 lines)
│   │   └── Class: RhetoricalDeviceDetector
│   │       ├── __init__(nlp)
│   │       ├── detect_devices(text) → dict
│   │       ├── _detect_anaphora(doc) → list
│   │       ├── _detect_epistrophe(doc) → list
│   │       ├── _detect_parallelism(doc) → list
│   │       ├── _detect_tricolon(doc) → list
│   │       ├── _detect_rhetorical_questions(doc) → list
│   │       ├── _detect_repetition(doc) → list
│   │       ├── _detect_emotional_appeals(doc) → list
│   │       ├── _calculate_persuasive_score(devices) → float
│   │       └── _is_rhetorical_speech(devices) → bool
│   │
│   ├── ml_classifier.py             # Speech type classifier (260 lines)
│   │   └── Class: SpeechTypeClassifier
│   │       ├── __init__()
│   │       ├── classify(transcript) → str
│   │       ├── _calculate_type_score(text, type) → float
│   │       └── _analyze_linguistic_features(text) → dict
│   │
│   ├── scoring.py                   # Hybrid scoring orchestrator (549 lines)
│   │   └── Class: HybridScoringSystem
│   │       ├── __init__()
│   │       ├── analyze_speech(transcript, grammar_results, vocab_results, fluency_results, rhetoric_results, speech_type, metadata) → dict
│   │       ├── _compile_deterministic_metrics(...) → dict
│   │       ├── _calculate_clarity_score(grammar_results) → float
│   │       ├── _calculate_rhetorical_score(rhetoric_results) → float
│   │       └── _calculate_confidence_score(fluency_results) → float
│   │
│   ├── llm_analysis.py              # LLM semantic analysis (411 lines)
│   │   └── Class: LLMAnalyzer
│   │       ├── __init__()
│   │       ├── analyze(transcript, deterministic_metrics) → dict
│   │       ├── _build_prompt(transcript, metrics) → str
│   │       ├── _call_llm(prompt) → str
│   │       ├── _call_groq(prompt) → str
│   │       ├── _call_openai_compatible(prompt) → str
│   │       ├── _call_anthropic(prompt) → str
│   │       ├── _parse_response(response) → dict
│   │       └── _get_fallback_response(reason) → dict
│   │
│   ├── fusion_engine.py             # Score fusion logic (349 lines)
│   │   └── Class: FusionEngine
│   │       ├── __init__()
│   │       ├── fuse_scores(deterministic, llm) → dict
│   │       ├── _adjust_weights_for_context(...) → dict
│   │       ├── _calculate_fused_scores(...) → dict
│   │       ├── _fuse_score(det_score, llm_score, weights) → float
│   │       ├── _calculate_overall_score(fused_scores) → float
│   │       ├── _calculate_grade(overall_score) → str
│   │       └── _generate_breakdown(...) → dict
│   │
│   ├── report_generator.py          # Report creation (447 lines)
│   │   └── Class: ReportGenerator
│   │       ├── __init__()
│   │       ├── generate_report(fused_results, deterministic, llm, metadata) → dict
│   │       ├── _generate_improvement_plan(...) → dict
│   │       ├── _generate_detailed_breakdown(...) → dict
│   │       ├── _calculate_contributions(fused_scores, overall) → dict
│   │       ├── _get_overall_assessment(grade) → str
│   │       ├── _get_persuasive_message(rhetoric_score) → str
│   │       └── _compile_insights(...) → dict
│   │
│   ├── feedback_generator.py        # Feedback templates (legacy, may be deprecated)
│   │
│   └── __pycache__/                 # Python bytecode cache [AUTO-GENERATED]
│
├── static/                          # Frontend files
│   ├── index.html                   # Main web interface (479 lines)
│   │   ├── Header section
│   │   ├── Input section (record, upload, text paste)
│   │   ├── Loading section (spinner, status)
│   │   ├── Results section (score, breakdown, analysis)
│   │   └── CSS styles (embedded)
│   │
│   └── app.js                       # Frontend JavaScript logic (785 lines)
│       ├── Recording functionality (MediaRecorder API)
│       ├── File upload handling
│       ├── Text input handling
│       ├── API communication (Fetch API)
│       ├── Response rendering
│       └── Error handling
│
├── uploads/                         # Temporary audio file storage [AUTO-CREATED]
│   └── *.wav, *.mp3, *.m4a, etc.    # Uploaded files (deleted after processing)
│
└── __pycache__/                     # Python bytecode cache [AUTO-GENERATED]
```

## 8.2 File Descriptions

### 8.2.1 Root Files

**app.py (586 lines)**
- Main FastAPI application entry point
- Defines all API endpoints
- Initializes modules (Whisper, spaCy, analyzers)
- Request/response handling
- Error handling and logging

**config.py (294 lines)**
- Central configuration management
- Model settings (Whisper, spaCy sizes)
- Server settings (host, port)
- Analysis thresholds (grammar, fluency, vocabulary)
- Scoring weights (domain weights, fusion weights)
- LLM settings (provider, model, API keys)
- Grade thresholds
- All configurable constants

**requirements.txt**
- Python package dependencies with versions
- Used by pip for installation

**setup.ps1**
- PowerShell script for Windows setup automation
- Creates virtual environment
- Installs dependencies
- Downloads spaCy model
- Creates necessary directories

**.env (user-created)**
```env
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
```

### 8.2.2 Module Files

Each module file contains a class or functions for specific analysis tasks. See sections 9-15 for detailed implementation.

### 8.2.3 Static Files

**index.html (479 lines)**
- Complete single-page application UI
- Three input modes: record, upload, text
- Results visualization
- Embedded CSS (no external stylesheets)

**app.js (785 lines)**
- Frontend logic
- MediaRecorder API integration
- Fetch API for backend communication
- DOM manipulation for UI updates

### 8.2.4 Runtime Directories

**uploads/**
- Temporary storage for uploaded audio files
- Files are deleted after processing
- Auto-created if missing

**__pycache__/**
- Python bytecode cache (auto-generated)
- Improves import performance
- Should be in .gitignore

## 8.3 Module Dependency Map

```
app.py
├── modules.transcription (WhisperTranscriber)
├── modules.preprocessing (TranscriptPreprocessor)
├── modules.grammar (SmartGrammarDetector)
├── modules.fluency (FluencyAnalyzer)
├── modules.vocabulary_analysis (analyze_vocabulary, calculate_vocabulary_score)
├── modules.rhetoric (RhetoricalDeviceDetector)
├── modules.ml_classifier (SpeechTypeClassifier)
├── modules.scoring (HybridScoringSystem)
│   ├── modules.llm_analysis (LLMAnalyzer)
│   ├── modules.fusion_engine (FusionEngine)
│   └── modules.report_generator (ReportGenerator)
└── config (all configuration constants)
```

---

# 9. Backend Architecture

## 9.1 FastAPI Application Structure

### 9.1.1 Application Initialization

```python
# app.py - Lines 1-65

"""
AI-Powered Speech Evaluation System - Redesigned
FastAPI Backend with Whisper + spaCy NLP + Linguistically Accurate Analysis
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os
from pathlib import Path

# Import all analysis modules
from modules.transcription import WhisperTranscriber
from modules.preprocessing import TranscriptPreprocessor
from modules.grammar import SmartGrammarDetector
from modules.rhetoric import RhetoricalDeviceDetector
from modules.fluency import FluencyAnalyzer
from modules.vocabulary_analysis import analyze_vocabulary, calculate_vocabulary_score
from modules.scoring import HybridScoringSystem
from modules.ml_classifier import SpeechTypeClassifier
import spacy

# Initialize FastAPI app with metadata
app = FastAPI(
    title="Speech Evaluation API",
    version="2.0.0",
    description="AI-powered speech analysis with hybrid architecture"
)

# Pydantic model for text input validation
class TextInput(BaseModel):
    text: str
    duration: Optional[float] = None  # Optional: estimated time in seconds
```

### 9.1.2 CORS Configuration

```python
# app.py - Lines 32-40

# CORS middleware to allow frontend access from any origin
# SECURITY NOTE: In production, restrict to specific domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ["https://yourdomain.com"] in production
    allow_credentials=True,
    allow_methods=["*"],  # or ["GET", "POST"]
    allow_headers=["*"],
)
```

**Production CORS Configuration:**
```python
# Restrict to specific origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://yourdomain.com",
        "https://app.yourdomain.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)
```

### 9.1.3 Directory Setup

```python
# app.py - Lines 42-44

# Create necessary directories
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)  # Create if doesn't exist
```

### 9.1.4 Module Initialization

```python
# app.py - Lines 46-60

# Initialize modules (done once at startup)
print("Initializing AI models...")

# Transcription
transcriber = WhisperTranscriber(model_size="base")  # From config.WHISPER_MODEL_SIZE

# Preprocessing
preprocessor = TranscriptPreprocessor()

# Load shared spaCy model (reused by multiple modules)
print("Loading spaCy model...")
nlp_model = spacy.load("en_core_web_sm")
print("OK - spaCy model loaded")

# Analysis modules (all receive nlp_model to avoid reloading)
grammar_detector = SmartGrammarDetector(nlp=nlp_model)
rhetoric_detector = RhetoricalDeviceDetector()  # Can load own nlp if needed
fluency_analyzer = FluencyAnalyzer(nlp=nlp_model)
scoring_system = HybridScoringSystem()  # Orchestrator
speech_classifier = SpeechTypeClassifier()

print("All modules initialized successfully")
```

### 9.1.5 Static File Serving

```python
# app.py - Lines 62-64

# Serve static files (frontend HTML/CSS/JS)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")
```

## 9.2 Route Definitions

### 9.2.1 Root Endpoint

```python
# app.py - Lines 165-170

@app.get("/")
async def root():
    """
    Serve the frontend HTML
    Returns: FileResponse with index.html
    """
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    return {"message": "Speech Evaluation API is running. Upload audio to /analyze-speech"}
```

**Purpose**: Serves the main web interface.

**Access**: `http://localhost:8000/`

### 9.2.2 Text Analysis Endpoint

```python
# app.py - Lines 172-287

@app.post("/analyze-text")
async def analyze_text(input_data: TextInput):
    """
    Endpoint for analyzing pasted text directly (no audio upload)
    
    Args:
        input_data: TextInput model with text and optional duration
        
    Returns:
        dict: Complete analysis results
        
    Raises:
        HTTPException(400): If no text provided
        HTTPException(500): If analysis fails
    """
    try:
        raw_transcript = input_data.text.strip()
        
        # Validation
        if not raw_transcript:
            raise HTTPException(status_code=400, detail="No text provided")
        
        # Estimate duration if not provided (assume 150 WPM)
        word_count = len(raw_transcript.split())
        duration_seconds = input_data.duration if input_data.duration else (word_count / 150) * 60
        
        # === ANALYSIS PIPELINE ===
        # (see Step-by-Step Data Flow for full details)
        
        # Step 1: Preprocess
        print("Preprocessing transcript...")
        cleaned_transcript = preprocessor.preprocess(raw_transcript)
        quality_metrics = preprocessor.detect_transcription_quality(cleaned_transcript)
        
        # Step 2: Classify speech type
        print("Classifying speech type...")
        speech_type = speech_classifier.classify(cleaned_transcript)
        
        # Step 3: Detect rhetorical devices
        print("Detecting rhetorical devices...")
        rhetoric_analysis = rhetoric_detector.detect_devices(cleaned_transcript)
        
        # Step 4: Grammar analysis
        print("Analyzing grammar...")
        grammar_analysis = grammar_detector.analyze_grammar(
            cleaned_transcript,
            rhetorical_context=rhetoric_analysis  # Prevents false positives
        )
        
        # Step 5: Fluency analysis
        print("Analyzing fluency...")
        fluency_analysis = fluency_analyzer.analyze_fluency(
            cleaned_transcript,
            speech_type=speech_type,
            duration_seconds=duration_seconds,
            grammar_error_rate=grammar_analysis.get("error_rate", 0)
        )
        
        # Step 6: Vocabulary analysis
        print("Analyzing vocabulary...")
        vocabulary_analysis = analyze_vocabulary(cleaned_transcript, nlp_model)
        vocabulary_score = calculate_vocabulary_score(vocabulary_analysis)
        
        # Step 7: Hybrid scoring (Layer 1 + Layer 2 + Layer 3)
        print("Running hybrid analysis...")
        
        # Compile results for hybrid system
        grammar_results = {
            "grammar_score": grammar_analysis["grammar_score"],
            "structural_errors": grammar_analysis.get("structural_errors", 0),
            "verb_construction_errors": grammar_analysis.get("verb_construction_errors", 0),
            "real_grammar_errors": grammar_analysis.get("real_grammar_errors", []),
            "word_count": word_count
        }
        
        vocabulary_results = {
            "vocabulary_score": vocabulary_score,
            "lexical_diversity": vocabulary_analysis["lexical_diversity"],
            "unique_word_count": vocabulary_analysis["unique_content_words"]
        }
        
        fluency_results = {
            "fluency_score": fluency_analysis["fluency_score"],
            "wpm": fluency_analysis["wpm"],
            "filler_count": fluency_analysis["filler_word_analysis"]["filler_count"],
            "filler_frequency": fluency_analysis["filler_word_analysis"]["filler_rate"],
            "word_count": word_count
        }
        
        metadata = {
            "word_count": word_count,
            "duration_seconds": duration_seconds,
            "speech_type": speech_type,
            "transcription_confidence": quality_metrics.get("overall_quality", 1.0),
            "wpm": fluency_analysis["wpm"]
        }
        
        # Run hybrid analysis (3-layer architecture)
        report = scoring_system.analyze_speech(
            transcript=cleaned_transcript,
            grammar_results=grammar_results,
            vocabulary_results=vocabulary_results,
            fluency_results=fluency_results,
            rhetoric_results=rhetoric_analysis,
            speech_type=speech_type,
            metadata=metadata
        )
        
        # Transform to frontend format
        frontend_response = transform_report_for_frontend(
            report=report,
            cleaned_transcript=cleaned_transcript,
            grammar_analysis=grammar_analysis,
            fluency_analysis=fluency_analysis,
            vocabulary_analysis=vocabulary_analysis,
            rhetoric_analysis=rhetoric_analysis,
            word_count=word_count,
            duration=duration_seconds,
            quality_metrics=quality_metrics,
            speech_type=speech_type
        )
        
        return frontend_response
    
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error analyzing text: {str(e)}")
```

**Request Format:**
```json
POST /analyze-text
Content-Type: application/json

{
  "text": "Today I want to discuss innovation...",
  "duration": 90.5  // optional
}
```

**Response Format:** (see section 17 for full schema)

### 9.2.3 Speech Analysis Endpoint

```python
# app.py - Lines 289-500 (approx)

@app.post("/analyze-speech")
async def analyze_speech(file: UploadFile = File(...)):
    """
    Endpoint for analyzing uploaded audio files
    
    Args:
        file: UploadFile object from FastAPI
        
    Returns:
        dict: Complete analysis results (same as analyze_text)
        
    Raises:
        HTTPException(400): If no file or invalid format
        HTTPException(500): If processing fails
    """
    try:
        # Validation
        if not file:
            raise HTTPException(status_code=400, detail="No audio file uploaded")
        
        # Check file extension
        allowed_extensions = [".wav", ".mp3", ".m4a", ".ogg", ".webm"]
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=415,
                detail=f"Unsupported format. Allowed: {', '.join(allowed_extensions)}"
            )
        
        # Save uploaded file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        print(f"File saved: {file_path}")
        
        # === TRANSCRIPTION ===
        print("Transcribing audio with Whisper...")
        transcription_result = transcriber.transcribe(str(file_path))
        
        raw_transcript = transcription_result["transcript"]
        duration = transcription_result["duration"]
        word_count = transcription_result["word_count"]
        
        print(f"Transcription complete: {word_count} words, {duration}s")
        
        # Rest of pipeline same as analyze_text
        # ... (preprocessing, classification, analysis, hybrid scoring)
        
        # Clean up temporary file
        try:
            os.remove(file_path)
        except:
            pass
        
        return frontend_response
    
    except HTTPException:
        raise
    except Exception as e:
        # Clean up on error
        if 'file_path' in locals():
            try:
                os.remove(file_path)
            except:
                pass
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error processing audio: {str(e)}")
```

**Request Format:**
```
POST /analyze-speech
Content-Type: multipart/form-data

file: (binary audio data)
```

### 9.2.4 Health Check Endpoint

```python
# app.py - Lines 560-570

@app.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring
    
    Returns:
        dict: System status
    """
    return {
        "status": "healthy",
        "version": "2.0.0",
        "whisper_loaded": transcriber.model is not None,
        "spacy_loaded": grammar_detector.nlp is not None
    }
```

**Response:**
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "whisper_loaded": true,
  "spacy_loaded": true
}
```

## 9.3 Request/Response Formats

### 9.3.1 TextInput Pydantic Model

```python
from pydantic import BaseModel
from typing import Optional

class TextInput(BaseModel):
    text: str
    duration: Optional[float] = None
    
    class Config:
        schema_extra = {
            "example": {
                "text": "Today I want to discuss the importance of innovation...",
                "duration": 90.5
            }
        }
```

**Validation:**
- `text`: Required, string type
- `duration`: Optional, float type, >= 0

**Auto-validation by FastAPI:**
- 422 Unprocessable Entity if validation fails

### 9.3.2 Response Schema

(See Section 17 for complete API contract)

**Structure:**
```json
{
  "score": {
    "overall": float,
    "grade": string,
    "breakdown": {
      "grammar": {"score": float, "contribution": float},
      "fluency": {"score": float, "contribution": float},
      "vocabulary": {"score": float, "contribution": float},
      "clarity": {"score": float, "contribution": float},
      "confidence": {"score": float, "contribution": float }
    }
  },
  "metadata": {...},
  "transcript": string,
  "analysis": {...},
  "improvement_plan": {...}
}
```

## 9.4 Middleware

### 9.4.1 CORS Middleware

Already covered in 9.1.2

### 9.4.2 Error Handling Middleware

```python
# Could add custom exception handler

from fastapi import Request
from fastapi.responses import JSONResponse

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Global exception handler for unhandled errors
    """
    import traceback
    traceback.print_exc()
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "error": str(exc)
        }
    )
```

## 9.5 Server Startup

```python
# app.py - Bottom of file

if __name__ == "__main__":
    print(">> Starting Speech Evaluation System...")
    print(">> Loading AI models (this may take a moment)...")
    uvicorn.run(
        app,
        host="0.0.0.0",  # Allow external connections
        port=8000,
        reload=False  # Set True for development
    )
```

**Development Mode:**
```python
uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
```

**Production Mode:**
```bash
# Use uvicorn directly for better control
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

---

# 10. Frontend Architecture

## 10.1 HTML Structure

### 10.1.1 Document Structure

`static/index.html` (479 lines)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Speech Evaluation System</title>
    
    <!-- Embedded CSS (no external stylesheets) -->
    <style>
        /* Styles defined here */
        /* See section 10.1.2 */
    </style>
</head>
<body>
    <!-- Application Container -->
    <div class="container">
        
        <!-- Header Section -->
        <div class="header">
            <h1>🎤 AI Speech Evaluation</h1>
            <p>Advanced speech analysis powered by AI</p>
        </div>
        
        <!-- Input Section -->
        <div id="inputSection" class="input-section">
            <h2>Choose Input Method</h2>
            
            <!-- Option 1: Audio Recording -->
            <div class="input-card">
                <h3>🎙️ Record Audio</h3>
                <button id="recordButton" class="btn-primary">
                    Start Recording
                </button>
                <p id="recordingStatus" class="status-text"></p>
            </div>
            
            <!-- Option 2: File Upload -->
            <div class="input-card">
                <h3>📁 Upload Audio File</h3>
                <input type="file" id="audioUpload" accept="audio/*">
                <p id="fileName" class="status-text"></p>
            </div>
            
            <!-- Option 3: Text Input -->
            <div class="input-card">
                <h3>📝 Paste Text</h3>
                <textarea id="textInput" placeholder="Paste your speech transcript here..."></textarea>
                <p id="textWordCount" class="status-text"></p>
            </div>
            
            <!-- Submit Button -->
            <button id="submitButton" class="btn-submit" disabled>
                Analyze Speech
            </button>
            <p id="statusMessage" class="status-message"></p>
        </div>
        
        <!-- Loading Section -->
        <div id="loadingSection" class="loading-section">
            <div class="spinner"></div>
            <h2>Analyzing your speech...</h2>
            <p>This may take 10-30 seconds</p>
        </div>
        
        <!-- Results Section -->
        <div id="resultsSection" class="results-section">
            <!-- Overall Score Card -->
            <div class="score-card">
                <h2>Overall Score</h2>
                <div class="score-display">
                    <span id="overallScore" class="score-number">--</span>
                    <span id="grade" class="grade-letter">-</span>
                </div>
            </div>
            
            <!-- Score Breakdown -->
            <div class="breakdown-section">
                <h3>Score Breakdown</h3>
                <div id="breakdownBars">
                    <!-- Dynamically populated -->
                </div>
            </div>
            
            <!-- Analysis Details -->
            <div class="analysis-details">
                <h3>Detailed Analysis</h3>
                <div id="analysisContent">
                    <!-- Dynamically populated -->
                </div>
            </div>
            
            <!-- Improvement Suggestions -->
            <div class="improvement-section">
                <h3>Improvement Plan</h3>
                <div id="suggestions">
                    <!-- Dynamically populated -->
                </div>
            </div>
            
            <!-- Transcript Display -->
            <div class="transcript-section">
                <h3>Transcript</h3>
                <p id="transcriptText"></p>
            </div>
            
            <!-- New Analysis Button -->
            <button id="newAnalysisButton" class="btn-secondary">
                Analyze Another Speech
            </button>
        </div>
    </div>
    
    <!-- JavaScript -->
    <script src="app.js"></script>
</body>
</html>
```

### 10.1.2 CSS Styling (Embedded)

```css
/* Global Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
}

/* Header */
.header {
    text-align: center;
    color: white;
    margin-bottom: 30px;
}

.header h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
}

/* Input Section */
.input-section {
    background: white;
    border-radius: 15px;
    padding: 30px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.input-card {
    border: 2px solid #e0e0e0;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 20px;
    transition: all 0.3s;
}

.input-card:hover {
    border-color: #667eea;
    background: #f8f9ff;
}

/* Buttons */
.btn-primary {
    background: #667eea;
    color: white;
    border: none;
    padding: 12px 30px;
    border-radius: 25px;
    font-size: 1em;
    cursor: pointer;
    transition: all 0.3s;
}

.btn-primary:hover {
    background: #5568d3;
    transform: translateY(-2px);
}

.btn-primary.recording {
    background: #dc3545;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}

/* Submit Button */
.btn-submit {
    width: 100%;
    background: #28a745;
    color: white;
    border: none;
    padding: 15px;
    border-radius: 10px;
    font-size: 1.2em;
    cursor: pointer;
    transition: all 0.3s;
}

.btn-submit:disabled {
    background: #ccc;
    cursor: not-allowed;
}

/* Loading Section */
.loading-section {
    display: none;
    text-align: center;
    background: white;
    border-radius: 15px;
    padding: 50px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.loading-section.active {
    display: block;
}

.spinner {
    border: 5px solid #f3f3f3;
    border-top: 5px solid #667eea;
    border-radius: 50%;
    width: 60px;
    height: 60px;
    animation: spin 1s linear infinite;
    margin: 0 auto 20px;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Results Section */
.results-section {
    display: none;
    background: white;
    border-radius: 15px;
    padding: 30px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.results-section.active {
    display: block;
}

.score-card {
    text-align: center;
    padding: 30px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 15px;
    color: white;
    margin-bottom: 30px;
}

.score-number {
    font-size: 4em;
    font-weight: bold;
}

.grade-letter {
    font-size: 3em;
    margin-left: 20px;
    opacity: 0.9;
}

/* Score Breakdown Bars */
.breakdown-bar {
    margin-bottom: 15px;
}

.breakdown-label {
    display: flex;
    justify-content: space-between;
    margin-bottom: 5px;
    font-weight: 500;
}

.progress-bar {
    height: 25px;
    background: #e0e0e0;
    border-radius: 15px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #667eea, #764ba2);
    transition: width 0.5s ease;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding-right: 10px;
    color: white;
    font-weight: bold;
}

/* Analysis Details */
.analysis-details {
    margin-top: 30px;
}

.analysis-item {
    border-left: 4px solid #667eea;
    padding-left: 15px;
    margin-bottom: 20px;
}

/* Suggestions */
.suggestion-card {
    background: #f8f9ff;
    border-left: 4px solid #667eea;
    padding: 15px;
    margin-bottom: 15px;
    border-radius: 5px;
}

.suggestion-card.severity-high {
    border-left-color: #dc3545;
}

.suggestion-card.severity-medium {
    border-left-color: #ffc107;
}

.suggestion-card.severity-low {
    border-left-color: #28a745;
}

/* Transcript */
.transcript-section {
    margin-top: 30px;
    padding: 20px;
    background: #f8f9ff;
    border-radius: 10px;
}

/* Responsive Design */
@media (max-width: 768px) {
    .header h1 {
        font-size: 1.8em;
    }
    
    .score-number {
        font-size: 3em;
    }
    
    .grade-letter {
        font-size: 2em;
    }
}
```

## 10.2 JavaScript Logic

### 10.2.1 Variable Declarations

`static/app.js` (785 lines)

```javascript
// Global variables
let mediaRecorder;          // MediaRecorder instance
let audioChunks = [];       // Recorded audio data
let recordedBlob = null;    // Final recorded audio blob
let uploadedFile = null;    // Uploaded file reference
let textInput = null;       // Text input content

// DOM element references
const recordButton = document.getElementById('recordButton');
const audioUpload = document.getElementById('audioUpload');
const textInputElement = document.getElementById('textInput');
const textWordCount = document.getElementById('textWordCount');
const submitButton = document.getElementById('submitButton');
const inputSection = document.getElementById('inputSection');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const statusMessage = document.getElementById('statusMessage');
const recordingStatus = document.getElementById('recordingStatus');
const fileName = document.getElementById('fileName');
```

### 10.2.2 Audio Recording Flow

```javascript
// Audio Recording with MediaRecorder API
recordButton.addEventListener('click', async () => {
    // Check if currently recording
    if (!mediaRecorder || mediaRecorder.state === 'inactive') {
        // START RECORDING
        try {
            // Request microphone access
            const stream = await navigator.mediaDevices.getUserMedia({ 
                audio: true 
            });
            
            // Create MediaRecorder instance
            mediaRecorder = new MediaRecorder(stream);
            
            // Event: Data available (during recording)
            mediaRecorder.ondataavailable = (event) => {
                audioChunks.push(event.data);
            };
            
            // Event: Recording stopped
            mediaRecorder.onstop = () => {
                // Create blob from chunks
                recordedBlob = new Blob(audioChunks, { type: 'audio/webm' });
                audioChunks = [];
                
                // Clear other input methods
                uploadedFile = null;
                textInput = null;
                
                // Enable submit button
                submitButton.disabled = false;
                
                // Update UI
                recordingStatus.textContent = 'Recording saved! Click "Analyze Speech" to continue.';
                recordingStatus.style.color = '#28a745';
                
                // Stop all media tracks (release microphone)
                stream.getTracks().forEach(track => track.stop());
            };
            
            // Start recording
            mediaRecorder.start();
            
            // Update UI
            recordButton.textContent = 'Stop Recording';
            recordButton.classList.add('recording');
            recordingStatus.textContent = 'Recording in progress...';
            recordingStatus.style.color = '#dc3545';
            
        } catch (error) {
            // Handle microphone access error
            console.error('Microphone error:', error);
            showStatus('error', 'Could not access microphone. Please check permissions.');
        }
    } else {
        // STOP RECORDING
        mediaRecorder.stop();
        
        // Update UI
        recordButton.textContent = 'Start Recording';
        recordButton.classList.remove('recording');
    }
});
```

**Browser Compatibility:**
- Chrome 49+
- Firefox 25+
- Safari 14+ (requires HTTPS)
- Edge 79+

### 10.2.3 File Upload Handling

```javascript
// File Upload
audioUpload.addEventListener('change', (event) => {
    const file = event.target.files[0];
    
    if (file) {
        // Store file reference
        uploadedFile = file;
        
        // Clear other input methods
        recordedBlob = null;
        textInput = null;
        
        // Update UI
        fileName.textContent = `Selected: ${file.name}`;
        fileName.style.color = '#28a745';
        
        // Enable submit button
        submitButton.disabled = false;
        
        // Clear other statuses
        recordingStatus.textContent = '';
        textInputElement.value = '';
        textWordCount.textContent = '';
    }
});
```

### 10.2.4 Text Input Handling

```javascript
// Text Input
textInputElement.addEventListener('input', (event) => {
    const text = event.target.value.trim();
    
    if (text.length > 0) {
        // Store text
        textInput = text;
        
        // Clear other input methods
        recordedBlob = null;
        uploadedFile = null;
        
        // Calculate word count
        const wordCount = text.split(/\s+/).filter(word => word.length > 0).length;
        
        // Update UI
        textWordCount.textContent = `${wordCount} words`;
        textWordCount.style.color = '#667eea';
        
        // Enable submit button
        submitButton.disabled = false;
        
        // Clear other statuses
        recordingStatus.textContent = '';
        fileName.textContent = '';
        
    } else {
        // Empty text
        textInput = null;
        textWordCount.textContent = '';
        submitButton.disabled = true;
    }
});
```

### 10.2.5 Submit and API Communication

```javascript
// Submit for Analysis
submitButton.addEventListener('click', async () => {
    // Check input type
    if (textInput) {
        // Text analysis
        await analyzeText(textInput);
        return;
    }
    
    // Audio analysis
    const audioToAnalyze = recordedBlob || uploadedFile;
    
    if (!audioToAnalyze) {
        showStatus('error', 'Please record audio, upload a file, or paste text first.');
        return;
    }
    
    // Show loading state
    inputSection.style.display = 'none';
    loadingSection.classList.add('active');
    resultsSection.classList.remove('active');
    
    // Prepare form data for multipart upload
    const formData = new FormData();
    
    if (recordedBlob) {
        // Recorded audio (WebM)
        formData.append('file', recordedBlob, 'recording.webm');
    } else {
        // Uploaded file
        formData.append('file', uploadedFile);
    }
    
    try {
        // API Call
        console.log('Sending audio to API...');
        
        const response = await fetch('http://localhost:8000/analyze-speech', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        // Parse JSON response
        const result = await response.json();
        
        console.log('Analysis complete:', result);
        
        // Display results
        displayResults(result);
        
    } catch (error) {
        console.error('Analysis error:', error);
        
        // Hide loading, show input again
        loadingSection.classList.remove('active');
        inputSection.style.display = 'block';
        
        // Show error message
        showStatus('error', `Analysis failed: ${error.message}`);
    }
});

// Text Analysis Function
async function analyzeText(text) {
    // Show loading
    inputSection.style.display = 'none';
    loadingSection.classList.add('active');
    resultsSection.classList.remove('active');
    
    try {
        console.log('Sending text to API...');
        
        const response = await fetch('http://localhost:8000/analyze-text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: text
                // duration: optional
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const result = await response.json();
        
        console.log('Analysis complete:', result);
        
        displayResults(result);
        
    } catch (error) {
        console.error('Analysis error:', error);
        
        loadingSection.classList.remove('active');
        inputSection.style.display = 'block';
        
        showStatus('error', `Analysis failed: ${error.message}`);
    }
}
```

### 10.2.6 Results Rendering

```javascript
// Display Results Function
function displayResults(data) {
    // Hide loading, show results
    loadingSection.classList.remove('active');
    resultsSection.classList.add('active');
    
    // === OVERALL SCORE ===
    const overallScore = data.score.overall;
    const grade = data.score.grade;
    
    document.getElementById('overallScore').textContent = overallScore.toFixed(1);
    document.getElementById('grade').textContent = grade;
    
    // Grade color
    const scoreCard = document.querySelector('.score-card');
    if (overallScore >= 90) {
        scoreCard.style.background = 'linear-gradient(135deg, #28a745, #20c997)';
    } else if (overallScore >= 80) {
        scoreCard.style.background = 'linear-gradient(135deg, #667eea, #764ba2)';
    } else if (overallScore >= 70) {
        scoreCard.style.background = 'linear-gradient(135deg, #ffc107, #ff9800)';
    } else {
        scoreCard.style.background = 'linear-gradient(135deg, #dc3545, #c82333)';
    }
    
    // === BREAKDOWN BARS ===
    const breakdownDiv = document.getElementById('breakdownBars');
    breakdownDiv.innerHTML = '';  // Clear
    
    const breakdown = data.score.breakdown;
    const domains = ['grammar', 'fluency', 'vocabulary', 'clarity', 'confidence'];
    
    domains.forEach(domain => {
        if (breakdown[domain]) {
            const score = breakdown[domain].score;
            const contribution = breakdown[domain].contribution;
            
            // Create bar HTML
            const barHTML = `
                <div class="breakdown-bar">
                    <div class="breakdown-label">
                        <span>${capitalize(domain)}</span>
                        <span>${score.toFixed(1)}/100 (contributes ${contribution.toFixed(1)} pts)</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: ${score}%">
                            ${score.toFixed(0)}%
                        </div>
                    </div>
                </div>
            `;
            
            breakdownDiv.innerHTML += barHTML;
        }
    });
    
    // === ANALYSIS DETAILS ===
    const analysisDiv = document.getElementById('analysisContent');
    analysisDiv.innerHTML = '';
    
    const analysis = data.analysis;
    
    // Grammar Details
    if (analysis.grammar) {
        const grammarHTML = `
            <div class="analysis-item">
                <h4>Grammar Analysis</h4>
                <p><strong>Score:</strong> ${analysis.grammar.score.toFixed(1)}/100</p>
                <p><strong>Errors Found:</strong> ${analysis.grammar.error_count}</p>
                <p><strong>Error Rate:</strong> ${(analysis.grammar.error_rate * 100).toFixed(2)}%</p>
                ${analysis.grammar.real_errors.length > 0 ? `
                    <p><strong>Detected Errors:</strong></p>
                    <ul>
                        ${analysis.grammar.real_errors.slice(0, 5).map(err => `
                            <li>
                                <strong>${err.type}:</strong> "${err.error}" → 
                                Suggestion: "${err.suggestion}"
                            </li>
                        `).join('')}
                    </ul>
                ` : '<p>✓ No grammar errors detected</p>'}
            </div>
        `;
        analysisDiv.innerHTML += grammarHTML;
    }
    
    // Fluency Details
    if (analysis.fluency) {
        const fluencyHTML = `
            <div class="analysis-item">
                <h4>Fluency Analysis</h4>
                <p><strong>Score:</strong> ${analysis.fluency.score.toFixed(1)}/100</p>
                <p><strong>Speaking Rate:</strong> ${analysis.fluency.wpm ? analysis.fluency.wpm.toFixed(0) : 'N/A'} WPM</p>
                <p><strong>Assessment:</strong> ${analysis.fluency.wpm_assessment || 'Unknown'}</p>
                <p><strong>Filler Words:</strong> ${analysis.fluency.filler_analysis.filler_count} instances</p>
            </div>
        `;
        analysisDiv.innerHTML += fluencyHTML;
    }
    
    // Vocabulary Details
    if (analysis.vocabulary) {
        const vocabHTML = `
            <div class="analysis-item">
                <h4>Vocabulary Analysis</h4>
                <p><strong>Score:</strong> ${analysis.vocabulary.score.toFixed(1)}/100</p>
                <p><strong>Lexical Diversity:</strong> ${(analysis.vocabulary.lexical_diversity * 100).toFixed(1)}%</p>
                <p><strong>Word Distribution:</strong></p>
                <ul>
                    <li>Common words: ${analysis.vocabulary.word_distribution.common_percentage.toFixed(1)}%</li>
                    <li>Academic words: ${analysis.vocabulary.word_distribution.academic_percentage.toFixed(1)}%</li>
                    <li>Advanced words: ${analysis.vocabulary.word_distribution.advanced_percentage.toFixed(1)}%</li>
                </ul>
                ${analysis.vocabulary.sophisticated_words ? `
                    <p><strong>Sophisticated Words Used:</strong> ${analysis.vocabulary.sophisticated_words}</p>
                ` : ''}
            </div>
        `;
        analysisDiv.innerHTML += vocabHTML;
    }
    
    // === IMPROVEMENT SUGGESTIONS ===
    const suggestionsDiv = document.getElementById('suggestions');
    suggestionsDiv.innerHTML = '';
    
    if (data.improvement_plan && data.improvement_plan.suggestions) {
        data.improvement_plan.suggestions.forEach(suggestion => {
            const severityClass = `severity-${suggestion.severity}`;
            
            const suggestionHTML = `
                <div class="suggestion-card ${severityClass}">
                    <h4>${capitalize(suggestion.category)}</h4>
                    <p><strong>Issue:</strong> ${suggestion.issue}</p>
                    <p>${suggestion.suggestion}</p>
                </div>
            `;
            
            suggestionsDiv.innerHTML += suggestionHTML;
        });
    } else {
        suggestionsDiv.innerHTML = '<p>Great job! No major areas for improvement detected.</p>';
    }
    
    // === TRANSCRIPT ===
    if (data.transcript) {
        document.getElementById('transcriptText').textContent = data.transcript;
    }
}

// Helper function
function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}
```

### 10.2.7 Error Handling

```javascript
// Show Status Message
function showStatus(type, message) {
    statusMessage.textContent = message;
    statusMessage.style.display = 'block';
    
    if (type === 'error') {
        statusMessage.style.color = '#dc3545';
        statusMessage.style.background = '#f8d7da';
    } else if (type === 'success') {
        statusMessage.style.color = '#28a745';
        statusMessage.style.background = '#d4edda';
    } else {
        statusMessage.style.color = '#856404';
        statusMessage.style.background = '#fff3cd';
    }
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        statusMessage.style.display = 'none';
    }, 5000);
}

// New Analysis Button
const newAnalysisButton = document.getElementById('newAnalysisButton');
newAnalysisButton.addEventListener('click', () => {
    // Reset state
    recordedBlob = null;
    uploadedFile = null;
    textInput = null;
    
    // Clear inputs
    audioUpload.value = '';
    textInputElement.value = '';
    
    // Reset UI
    fileName.textContent = '';
    recordingStatus.textContent = '';
    textWordCount.textContent = '';
    submitButton.disabled = true;
    
    // Show input section
    resultsSection.classList.remove('active');
    inputSection.style.display = 'block';
});
```

## 10.3 API Integration Flow

```
[User Action]
    ↓
[Event Listener]
    ↓
[Prepare Request]
    ├── Audio: FormData with file
    └── Text: JSON with text field
    ↓
[Fetch API Call]
    ├── POST /analyze-speech (multipart/form-data)
    └── POST /analyze-text (application/json)
    ↓
[Loading State]
    - Hide input section
    - Show loading spinner
    ↓
[Await Response]
    ↓
[Parse JSON]
    ↓
[Render Results]
    - Display scores
    - Show breakdown bars
    - Render analysis details
    - Display suggestions
    - Show transcript
    ↓
[User Reviews Results]
    ↓
[Click "New Analysis"]
    ↓
[Reset State & UI]
```

---

# 11. Whisper Integration

## 11.1 Model Selection

**Chosen Model:** `base`

**Rationale:**
- Balance between speed and accuracy
- 1GB RAM requirement (accessible)
- ~95% accuracy on clear English speech
- Processing time: ~0.4x real-time (2-min speech → 48s)

**Model Comparison:**

| Model | Parameters | RAM | Accuracy | Speed (relative) |
|-------|-----------|-----|----------|-----------------|
| tiny | 39M | ~1GB | ~85% | 10x |
| base | 74M | ~1GB | ~95% | 7x |
| small | 244M | ~2GB | ~96% | 4x |
| medium | 769M | ~5GB | ~97% | 2x |
| large | 1550M | ~10GB | ~98% | 1x |

## 11.2 Audio Preprocessing

### 11.2.1 Format Support

**Supported Formats:**
- WAV (.wav) - Lossless, best quality
- MP3 (.mp3) - Most common, good quality
- M4A (.m4a) - Apple format, good quality
- OGG (.ogg) - Open format
- WebM (.webm) - Browser recording format

**Format Handling:**
```python
# Whisper automatically handles format conversion via FFmpeg
# No manual preprocessing required for common formats
```

### 11.2.2 Audio Requirements

**Optimal Settings:**
- Sample Rate: 16kHz or higher
- Channels: Mono (stereo converted automatically)
- Bitrate: 128kbps minimum
- Duration: < 5 minutes (configurable)
- Background Noise: Minimal

**Quality Impact:**
| Condition | Accuracy Impact |
|-----------|----------------|
| Clear audio, 16kHz+ | Baseline (95%) |
| Background noise (moderate) | -5% to -10% |
| Low sample rate (<8kHz) | -10% to -20% |
| Heavy accent | -5% to -15% |
| Multiple speakers (overlapping) | -20% to -40% |

## 11.3 Transcription Flow

### 11.3.1 Implementation

`modules/transcription.py`

```python
"""
Whisper Transcription Module
Handles audio transcription using OpenAI Whisper model
"""

import whisper
import warnings
warnings.filterwarnings("ignore")


class WhisperTranscriber:
    def __init__(self, model_size="base"):
        """
        Initialize Whisper model
        
        Args:
            model_size: Model size (tiny/base/small/medium/large)
        """
        print(f"Loading Whisper model: {model_size}...")
        self.model = whisper.load_model(model_size)
        print("OK - Whisper model loaded successfully")
    
    def transcribe(self, audio_path):
        """
        Transcribe audio file to text
        
        Args:
            audio_path: Path to audio file (str or Path)
            
        Returns:
            dict: {
                "transcript": str,
                "duration": float (seconds),
                "word_count": int,
                "words_with_timestamps": list,
                "language": str
            }
            
        Raises:
            Exception: If transcription fails
        """
        try:
            # Transcribe with word-level timestamps
            result = self.model.transcribe(
                audio_path,
                word_timestamps=True,  # Enable word-level timing
                verbose=False          # Suppress progress output
            )
            
            # Extract transcript text
            transcript = result["text"].strip()
            
            # Calculate duration (from last segment end time)
            segments = result.get("segments", [])
            duration = segments[-1].get("end", 0) if segments else 0
            
            # Count words
            word_count = len(transcript.split())
            
            # Extract word-level data if available
            words_with_timestamps = []
            for segment in segments:
                if "words" in segment:
                    for word in segment["words"]:
                        words_with_timestamps.append({
                            "word": word.get("word", "").strip(),
                            "start": word.get("start", 0),
                            "end": word.get("end", 0),
                            "confidence": word.get("probability", 0.0)
                        })
            
            return {
                "transcript": transcript,
                "duration": round(duration, 2),
                "word_count": word_count,
                "words_with_timestamps": words_with_timestamps,
                "language": result.get("language", "en")
            }
        
        except Exception as e:
            raise Exception(f"Transcription failed: {str(e)}")
    
    def calculate_pauses(self, words_with_timestamps, threshold=1.0):
        """
        Detect long pauses between words
        
        Args:
            words_with_timestamps: List of word dicts from transcribe()
            threshold: Minimum pause duration in seconds (default: 1.0)
            
        Returns:
            list: [{
                "after_word": str,
                "before_word": str,
                "duration": float,
                "timestamp": float
            }]
        """
        pauses = []
        
        for i in range(len(words_with_timestamps) - 1):
            current_end = words_with_timestamps[i]["end"]
            next_start = words_with_timestamps[i + 1]["start"]
            pause_duration = next_start - current_end
            
            if pause_duration >= threshold:
                pauses.append({
                    "after_word": words_with_timestamps[i]["word"],
                    "before_word": words_with_timestamps[i + 1]["word"],
                    "duration": round(pause_duration, 2),
                    "timestamp": round(current_end, 2)
                })
        
        return pauses
```

### 11.3.2 Whisper Output Structure

**Full Result Object:**
```python
{
    "text": "This is the complete transcription...",
    "segments": [
        {
            "id": 0,
            "seek": 0,
            "start": 0.0,
            "end": 3.5,
            "text": "This is the complete",
            "tokens": [50364, 50365, ...],
            "temperature": 0.0,
            "avg_logprob": -0.15,
            "compression_ratio": 1.5,
            "no_speech_prob": 0.01,
            "words": [
                {
                    "word": "This",
                    "start": 0.0,
                    "end": 0.2,
                    "probability": 0.95
                },
                {
                    "word": "is",
                    "start": 0.2,
                    "end": 0.4,
                    "probability": 0.99
                },
                # ...
            ]
        }
    ],
    "language": "en"
}
```

### 11.3.3 Confidence Score Calculation

```python
# Calculate average confidence from word probabilities
def calculate_confidence(words_with_timestamps):
    """
    Calculate overall transcription confidence
    
    Args:
        words_with_timestamps: List of word dicts with 'confidence' field
        
    Returns:
        float: Average confidence (0.0 to 1.0)
    """
    if not words_with_timestamps:
        return 1.0  # Assume perfect if no data
    
    confidences = [w["confidence"] for w in words_with_timestamps if w["confidence"] > 0]
    
    if not confidences:
        return 1.0
    
    return sum(confidences) / len(confidences)
```

### 11.3.4 Error Handling

```python
# Common errors and handling
try:
    result = transcriber.transcribe(audio_path)
except FileNotFoundError:
    # Audio file not found
    raise HTTPException(status_code=404, detail="Audio file not found")
except Exception as e:
    if "ffmpeg" in str(e).lower():
        # FFmpeg not installed or not in PATH
        raise HTTPException(
            status_code=500,
            detail="Audio processing error: FFmpeg not available"
        )
    else:
        # Other transcription errors
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(e)}"
        )
```

## 11.4 Performance Optimization

### 11.4.1 Model Loading Strategy

```python
# Load model once at startup (not per request)
# app.py initialization section

transcriber = WhisperTranscriber(model_size="base")  # Loaded once
```

**Impact:**
- Model loading: ~2-5 seconds
- If loaded per request: +2-5s per analysis
- Current approach: One-time cost at startup

### 11.4.2 GPU Acceleration (Optional)

```python
# Whisper automatically uses GPU if available
import torch

if torch.cuda.is_available():
    print("CUDA available, Whisper will use GPU")
    # ~3-5x faster on NVIDIA GPUs
else:
    print("CUDA not available, using CPU")
```

**GPU vs CPU Performance:**
| Hardware | 2-min Speech | 5-min Speech |
|----------|--------------|--------------|
| CPU (4 cores, 3GHz) | ~8-12s | ~20-30s |
| GPU (NVIDIA RTX 3060) | ~2-3s | ~5-8s |

### 11.4.3 Batch Processing (Future)

```python
# For multiple files, use batch transcription
# (Requires custom implementation, not built into Whisper)

def batch_transcribe(audio_paths, batch_size=4):
    """
    Transcribe multiple files in batches
    """
    results = []
    for i in range(0, len(audio_paths), batch_size):
        batch = audio_paths[i:i+batch_size]
        # Process batch (would need threading/multiprocessing)
        pass
    return results
```

---

# 12. spaCy NLP Analysis

## 12.1 Model Selection

**Model:** `en_core_web_sm` v3.7.1

**Components:**
- Tokenizer
- Tagger (POS tagging)
- Parser (dependency parsing)
- NER (Named Entity Recognition - not currently used)
- Attribute Ruler
- Lemmatizer

**Model Statistics:**
- Size: 12MB
- Processing Speed: ~10,000 words/second on CPU
- Accuracy: ~97% POS tagging, ~94% dependency parsing

## 12.2 Linguistic Features Extracted

### 12.2.1 Part-of-Speech (POS) Tagging

```python
import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("The cat sat on the mat.")

for token in doc:
    print(f"{token.text}: {token.pos_}")
    
# Output:
# The: DET
# cat: NOUN
# sat: VERB
# on: ADP
# the: DET
# mat: NOUN
# .: PUNCT
```

**POS Tags Used:**
- **NOUN**: Nouns (cat, innovation, system)
- **VERB**: Verbs (run, think, is)
- **ADJ**: Adjectives (big, beautiful, important)
- **ADV**: Adverbs (quickly, very, extremely)
- **ADP**: Adpositions/prepositions (in, on, at)
- **DET**: Determiners (the, a, this)
- **PRON**: Pronouns (I, you, it)
- **AUX**: Auxiliary verbs (is, have, will)
- **PUNCT**: Punctuation

### 12.2.2 Dependency Parsing

```python
for token in doc:
    print(f"{token.text} -> {token.dep_} -> {token.head.text}")

# Example output:
# The -> det -> cat
# cat -> nsubj -> sat
# sat -> ROOT -> sat
# on -> prep -> sat
# the -> det -> mat
# mat -> pobj -> on
```

**Dependency Labels Used:**

| Label | Meaning | Example |
|-------|---------|---------|
| `nsubj` | Nominal subject | "The **cat** sat" |
| `ROOT` | Root of sentence | "The cat **sat**" |
| `det` | Determiner | "**The** cat" |
| `prep` | Preposition modifier | "sat **on** the mat" |
| `pobj` | Object of preposition | "on the **mat**" |
| `aux` | Auxiliary | "**has** been running" |
| `auxpass` | Passive auxiliary | "was **seen**" |
| `dobj` | Direct object | "ate **pizza**" |
| `acomp` | Adjectival complement | "seems **happy**" |
| `xcomp` | Open clausal complement | "wants **to run**" |

**Full List:** See [spaCy documentation](https://spacy.io/api/annotation#dependency-parsing)

### 12.2.3 Lemmatization

```python
for token in doc:
    print(f"{token.text} -> {token.lemma_}")

# Example:
# running -> run
# cats -> cat
# better -> good
# went -> go
```

**Used For:**
- Vocabulary analysis (counting unique words)
- Filler word detection (normalizing forms)

### 12.2.4 Sentence Segmentation

```python
doc = nlp("First sentence. Second sentence! Third sentence?")

for sent in doc.sents:
    print(sent.text)

# Output:
# First sentence.
# Second sentence!
# Third sentence?
```

**Used For:**
- Grammar analysis (checking sentence structure)
- Fluency analysis (sentence flow)
- Rhetoric detection (anaphora, epistrophe)

## 12.3 Custom Processing Pipeline

### 12.3.1 Token Filters

```python
def is_content_word(token):
    """
    Check if token is a content word (for vocabulary analysis)
    
    Args:
        token: spaCy Token object
        
    Returns:
        bool: True if content word
    """
    return (
        token.pos_ in ["NOUN", "VERB", "ADJ", "ADV"] and
        not token.is_stop and
        not token.is_punct and
        not token.is_space and
        len(token.text) > 1
    )

# Usage:
content_words = [token for token in doc if is_content_word(token)]
```

### 12.3.2 Dependency Pattern Matching

```python
def find_verb_constructions(doc):
    """
    Find modal + verb constructions (e.g., "can go", "should have gone")
    
    Args:
        doc: spaCy Doc object
        
    Returns:
        list: [(modal_token, verb_token), ...]
    """
    constructions = []
    
    for token in doc:
        # Modal verbs
        if token.pos_ == "AUX" and token.dep_ == "aux":
            # Find the main verb it modifies
            head = token.head
            if head.pos_ == "VERB":
                constructions.append((token, head))
    
    return constructions

# Example usage in grammar detector
# See modules/grammar.py for full implementation
```

### 12.3.3 Phrase Extraction

```python
def extract_noun_phrases(doc):
    """
    Extract noun phrases
    
    Args:
        doc: spaCy Doc object
        
    Returns:
        list: [str, ...]
    """
    return [chunk.text for chunk in doc.noun_chunks]

# Example:
doc = nlp("The big red car drove down the street.")
phrases = extract_noun_phrases(doc)
# ['The big red car', 'the street']
```

## 12.4 Performance Considerations

### 12.4.1 Model Loading

```python
# Load once at startup (shared across modules)
# app.py
nlp_model = spacy.load("en_core_web_sm")

# Pass to modules
grammar_detector = SmartGrammarDetector(nlp=nlp_model)
fluency_analyzer = FluencyAnalyzer(nlp=nlp_model)
# vocabulary_analysis uses nlp_model directly
```

**Impact:**
- Model loading time: ~0.5-1 second
- Shared model saves ~1-2 seconds per request

### 12.4.2 Processing Speed

**Benchmarks:**
- 100 words: ~10ms
- 500 words: ~50ms
- 1000 words: ~100ms

**Optimization:**
```python
# Disable unused components for faster processing
nlp = spacy.load("en_core_web_sm", disable=["ner"])  # Skip NER if not needed
```

---

# 13. Deterministic Analysis Layer

## 13.1 Grammar Analysis Algorithm

### 13.1.1 SmartGrammarDetector Class

`modules/grammar.py` (984 lines)

**Purpose:** Detect grammar errors using dependency parsing and linguistic rules, with false positive reduction.

**Key Innovation:** Context-aware detection that distinguishes intentional rhetorical devices from actual errors.

### 13.1.2 Grammar Checking Methods

#### A. Sentence Structure Analysis

```python
def _check_sentence_structure(self, doc, rhetorical_context):
    """
    Check for structural errors:
    - Sentence fragments (missing main verb)
    - Run-on sentences (missing punctuation)
    - Incomplete clauses
    
    Args:
        doc: spaCy Doc object
        rhetorical_context: Dict from RhetoricalDeviceDetector
        
    Returns:
        list: [{"type": str, "error": str, "suggestion": str, "severity": str}, ...]
    """
    errors = []
    
    for sent in doc.sents:
        sent_text = sent.text.strip()
        
        # Skip very short sentences (likely titles/headings)
        if len(sent) < 3:
            continue
        
        # Check if sentence has a ROOT verb
        has_root_verb = any(token.dep_ == "ROOT" and token.pos_ in ["VERB", "AUX"] for token in sent)
        
        if not has_root_verb:
            # Potential fragment
            
            # FALSE POSITIVE FILTER: Check if it's a rhetorical question or exclamation
            if sent_text.endswith("?") or sent_text.endswith("!"):
                # Could be intentional (e.g., "Why not?", "Great!")
                continue
            
            # FALSE POSITIVE FILTER: Check if short and in list context
            if len(sent) < 5 and any(token.pos_ == "NOUN" for token in sent):
                # Likely a list item
                continue
            
            # FALSE POSITIVE FILTER: Check if it's an intentional fragment for emphasis
            # (detected by rhetoric analyzer)
            is_rhetorical = rhetorical_context.get("is_rhetorical_speech", False)
            if is_rhetorical and len(sent) < 10:
                # Likely intentional short fragment for emphasis
                continue
            
            # If passes all filters, mark as error
            errors.append({
                "type": "Sentence Fragment",
                "error": sent_text,
                "suggestion": "Consider adding a main verb or combining with adjacent sentence.",
                "severity": "high"
            })
    
    return errors
```

**Example:**
- ❌ Error: "The cat. Sat on the mat." (Caught: fragment)
- ✓ OK: "Why not?" (Rhetorical question)
- ✓ OK: "Innovation. Progress. Success." (Rhetorical tricolon)

#### B. Verb Construction Checking

```python
def _check_verb_constructions(self, doc):
    """
    Check for verb errors:
    - Modal + non-base verb (e.g., "can goes" should be "can go")
    - Perfect tense errors (e.g., "have went" should be "have gone")
    - Passive voice errors
    
    Returns:
        list: Error dicts
    """
    errors = []
    
    for token in doc:
        # Check modal + verb construction
        if self._is_modal_verb(token):
            # Find the verb it modifies
            for child in token.children:
                if child.dep_ == "xcomp" and child.pos_ == "VERB":
                    # Check if verb is in base form
                    if child.tag_ != "VB":  # VB = base form
                        base_form = self._get_base_form(child)
                        
                        errors.append({
                            "type": "Modal Verb Construction",
                            "error": f"{token.text} {child.text}",
                            "suggestion": f"Use base form: '{token.text} {base_form}'",
                            "severity": "medium"
                        })
        
        # Check perfect tense (have/has/had + past participle)
        if token.lemma_ in ["have", "has", "had"] and token.pos_ == "AUX":
            for child in token.children:
                if child.dep_ in ["xcomp", "ccomp"] and child.pos_ == "VERB":
                    # Should be past participle (VBN)
                    if child.tag_ not in ["VBN"]:
                        errors.append({
                            "type": "Perfect Tense Error",
                            "error": f"{token.text} {child.text}",
                            "suggestion": f"Use past participle: '{token.text} {child.lemma_}ed' or check irregular form",
                            "severity": "medium"
                        })
    
    return errors

def _is_modal_verb(self, token):
    """Check if token is a modal verb"""
    modals = ["can", "could", "may", "might", "must", "shall", "should", "will", "would"]
    return token.lemma_.lower() in modals and token.pos_ == "AUX"

def _get_base_form(self, token):
    """Get base form of verb (lemma)"""
    return token.lemma_
```

**Example:**
- ❌ Error: "She can goes to the store" → "She can go to the store"
- ❌ Error: "They have went home" → "They have gone home"
- ✓ OK: "He should have been running"

#### C. Subject-Verb Agreement

```python
def _check_subject_verb_agreement(self, doc):
    """
    Check if subjects agree with verbs in number (singular/plural)
    
    Returns:
        list: Error dicts
    """
    errors = []
    
    for token in doc:
        # Find verbs
        if token.pos_ == "VERB" or (token.pos_ == "AUX" and token.dep_ == "ROOT"):
            # Find subject
            subject = None
            for child in token.children:
                if child.dep_ in ["nsubj", "nsubjpass"]:
                    subject = child
                    break
            
            if subject:
                # Check agreement
                subject_is_plural = (
                    subject.tag_ in ["NNS", "NNPS"] or  # Plural nouns
                    subject.lemma_ in ["we", "they", "you"]  # Plural pronouns
                )
                
                verb_is_plural = (
                    token.tag_ in ["VBP", "VBZ"] and token.tag_ == "VBP"  # VBP = non-3rd person singular
                )
                
                # Special case: 3rd person singular present
                if subject.tag_ in ["NN", "NNP"] or subject.lemma_ in ["he", "she", "it"]:
                    # Subject is singular 3rd person
                    if token.tag_ == "VBP":  # Should be VBZ
                        errors.append({
                            "type": "Subject-Verb Agreement",
                            "error": f"{subject.text} {token.text}",
                            "suggestion": f"'{subject.text}' is singular, use '{token.text}s' or check verb form",
                            "severity": "medium"
                        })
    
    return errors
```

**Example:**
- ❌ Error: "The cat run fast" → "The cat runs fast"
- ❌ Error: "They was happy" → "They were happy"
- ✓ OK: "The cats run fast"

#### D. Article Usage

```python
def _check_article_usage(self, doc):
    """
    Check for article errors with nouns
    
    FALSE POSITIVE PREVENTION:
    - Uncountable nouns (water, information)
    - Plural nouns (cats, ideas)
    - Proper nouns (John, Microsoft)
    - Abstract nouns (freedom, justice)
    
    Returns:
        list: Error dicts
    """
    errors = []
    
    # CRITICAL: Set of known uncountable/mass nouns
    uncountable_nouns = {
        "information", "knowledge", "research", "evidence", "data",
        "advice", "equipment", "furniture", "luggage", "homework",
        "music", "art", "literature", "progress", "traffic",
        "water", "air", "rice", "sugar", "money", "time"
    }
    
    # Abstract nouns (often used without articles)
    abstract_nouns = {
        "freedom", "justice", "equality", "democracy", "capitalism",
        "socialism", "innovation", "creativity", "leadership"
    }
    
    for token in doc:
        # Find singular countable nouns
        if token.pos_ == "NOUN" and token.tag_ == "NN":  # NN = singular noun
            # Skip if uncountable
            if token.lemma_.lower() in uncountable_nouns:
                continue
            
            # Skip if abstract noun used in general sense
            if token.lemma_.lower() in abstract_nouns:
                # Check if used specifically (with "the") or generally (no article)
                # If no determiner, likely correct
                has_det = any(child.dep_ == "det" for child in token.children)
                if not has_det:
                    continue  # OK: "Freedom is important"
            
            # Check if has determiner (a/an/the)
            determiners = [child for child in token.children if child.dep_ == "det"]
            
            if not determiners:
                # No article, might be error (unless proper noun or other exception)
                
                # Skip proper nouns
                if token.tag_ == "NNP":
                    continue
                
                # Skip if part of compound
                if token.dep_ == "compound":
                    continue
                
                # Skip if possessive modifier present
                if any(child.dep_ == "poss" for child in token.children):
                    continue  # "His cat"
                
                # Mark as potential error
                errors.append({
                    "type": "Missing Article",
                    "error": f"{token.text}",
                    "suggestion": f"Consider adding an article: 'a {token.text}' or 'the {token.text}'",
                    "severity": "low"
                })
    
    return errors
```

**Example:**
- ❌ Error: "I saw cat" → "I saw a cat"
- ✓ OK: "I saw water" (uncountable)
- ✓ OK: "Freedom is important" (abstract, general)
- ✓ OK: "I saw cats" (plural)

### 13.1.3 Grammar Score Calculation

```python
def _calculate_grammar_score(self, errors):
    """
    Calculate grammar score from detected errors
    
    Formula:
    score = 100 - (structural_errors * 15) - (verb_errors * 10) - (minor_errors * 5)
    
    Clamped to [0, 100]
    
    Args:
        errors: List of error dicts
        
    Returns:
        float: Score 0-100
    """
    structural_count = 0
    verb_count = 0
    minor_count = 0
    
    for error in errors:
        if error["severity"] == "high":
            structural_count += 1
        elif error["severity"] == "medium":
            verb_count += 1
        else:  # low
            minor_count += 1
    
    penalty = (structural_count * 15) + (verb_count * 10) + (minor_count * 5)
    
    score = 100 - penalty
    
    return max(0, min(100, score))
```

**Penalty Scale:**
- Structural error (sentence fragment): -15 points
- Verb error (modal + wrong form): -10 points
- Minor error (article): -5 points

**Examples:**
- 0 errors → 100 score
- 1 structural error → 85 score
- 2 verb errors → 80 score
- 1 structural + 2 verb + 1 minor → 60 score

## 13.2 Fluency Analysis Algorithm

### 13.2.1 FluencyAnalyzer Class

`modules/fluency.py` (349 lines)

**Purpose:** Assess speaking fluency based on WPM, filler words, and sentence flow.

### 13.2.2 WPM Calculation

```python
def _calculate_wpm(self, word_count, duration_seconds):
    """
    Calculate words per minute
    
    Formula:
    WPM = (word_count / duration_seconds) * 60
    
    Args:
        word_count: Total words
        duration_seconds: Speech duration in seconds
        
    Returns:
        float: WPM value
    """
    if duration_seconds <= 0:
        return 0
    
    return (word_count / duration_seconds) * 60
```

### 13.2.3 WPM Assessment

```python
def _assess_wpm(self, wpm, speech_type):
    """
    Assess WPM based on speech type
    
    Optimal WPM ranges:
    - Persuasive: 150-180 (engaging, energetic)
    - Informative: 130-160 (clear, measured)
    - Conversational: 140-170 (natural)
    - Storytelling: 120-150 (dramatic, paced)
    
    Args:
        wpm: Calculated WPM
        speech_type: Speech classification
        
    Returns:
        str: Assessment ("Excellent", "Good", "Too Fast", "Too Slow")
    """
    # Define ranges
    ranges = {
        "persuasive": (150, 180),
        "informative": (130, 160),
        "conversational": (140, 170),
        "storytelling": (120, 150)
    }
    
    optimal_min, optimal_max = ranges.get(speech_type, (130, 170))
    
    if wpm < optimal_min * 0.7:
        return "Too Slow"
    elif wpm < optimal_min:
        return "Slightly Slow"
    elif wpm <= optimal_max:
        return "Excellent"
    elif wpm <= optimal_max * 1.2:
        return "Slightly Fast"
    else:
        return "Too Fast"
```

### 13.2.4 Filler Word Detection

```python
def _analyze_fillers(self, doc):
    """
    Detect filler words and calculate frequency
    
    Filler words:
    - um, uh, ah, er
    - like (when not comparative)
    - you know, I mean
    - sort of, kind of
    - basically, actually, literally
    
    Args:
        doc: spaCy Doc object
        
    Returns:
        dict: {
            "filler_count": int,
            "filler_rate": float (per 100 words),
            "fillers": [{"word": str, "count": int}, ...]
        }
    """
    # Filler patterns
    single_word_fillers = {"um", "uh", "ah", "er", "like", "basically", "actually", "literally"}
    
    multi_word_fillers = {
        "you know": ["you", "know"],
        "i mean": ["i", "mean"],
        "sort of": ["sort", "of"],
        "kind of": ["kind", "of"]
    }
    
    filler_counts = {}
    total_fillers = 0
    
    # Detect single-word fillers
    for token in doc:
        if token.text.lower() in single_word_fillers:
            # Special case: "like" - check if it's comparative
            if token.text.lower() == "like":
                # Skip if used as comparison ("like a cat")
                if token.dep_ in ["prep", "mark"]:
                    continue
            
            word = token.text.lower()
            filler_counts[word] = filler_counts.get(word, 0) + 1
            total_fillers += 1
    
    # Detect multi-word fillers
    tokens = [t.text.lower() for t in doc]
    for phrase, words in multi_word_fillers.items():
        count = 0
        for i in range(len(tokens) - len(words) + 1):
            if tokens[i:i+len(words)] == words:
                count += 1
        
        if count > 0:
            filler_counts[phrase] = count
            total_fillers += count
    
    # Calculate rate (per 100 words)
    word_count = len([t for t in doc if not t.is_punct and not t.is_space])
    filler_rate = (total_fillers / word_count * 100) if word_count > 0 else 0
    
    # Format for output
    fillers_list = [{"word": word, "count": count} for word, count in filler_counts.items()]
    fillers_list.sort(key=lambda x: x["count"], reverse=True)
    
    return {
        "filler_count": total_fillers,
        "filler_rate": round(filler_rate, 2),
        "fillers": fillers_list
    }
```

**Filler Rate Impact:**
- 0-1%: Excellent (professional)
- 1-3%: Good (minor distractions)
- 3-5%: Fair (noticeable)
- > 5%: Poor (frequent distractions)

### 13.2.5 Sentence Flow Analysis

```python
def _analyze_sentence_flow(self, doc):
    """
    Analyze transition quality and sentence variety
    
    Metrics:
    - Average sentence length (words)
    - Sentence length variety (std deviation)
    - Transition word usage
    
    Args:
        doc: spaCy Doc object
        
    Returns:
        dict: {
            "avg_sentence_length": float,
            "sentence_variety": float,
            "transition_usage": int,
            "flow_rating": str
        }
    """
    sentences = list(doc.sents)
    
    if len(sentences) < 2:
        return {"flow_rating": "Insufficient data"}
    
    # Sentence lengths
    lengths = [len([t for t in sent if not t.is_punct]) for sent in sentences]
    avg_length = sum(lengths) / len(lengths)
    
    # Variety (standard deviation)
    variance = sum((l - avg_length) ** 2 for l in lengths) / len(lengths)
    variety = variance ** 0.5
    
    # Transition words
    transitions = {
        "however", "therefore", "furthermore", "moreover", "consequently",
        "additionally", "nevertheless", "meanwhile", "thus", "hence",
        "first", "second", "finally", "in conclusion", "to summarize"
    }
    
    transition_count = sum(1 for token in doc if token.text.lower() in transitions)
    
    # Flow rating
    if avg_length >= 10 and avg_length <= 25 and variety >= 3:
        flow_rating = "Excellent"
    elif avg_length >= 7 and avg_length <= 30:
        flow_rating = "Good"
    else:
        flow_rating = "Needs Improvement"
    
    return {
        "avg_sentence_length": round(avg_length, 1),
        "sentence_variety": round(variety, 1),
        "transition_usage": transition_count,
        "flow_rating": flow_rating
    }
```

### 13.2.6 Fluency Score Calculation

```python
def _calculate_fluency_score(self, wpm, wpm_assessment, filler_analysis, flow_analysis, 
                              speech_type, grammar_error_rate):
    """
    Calculate overall fluency score
    
    Formula:
    score = (WPM_component * 0.4) + (filler_component * 0.3) + (flow_component * 0.3)
    
    Where:
    - WPM_component: 0-100 based on WPM assessment
    - filler_component: 100 - (filler_rate * 15)
    - flow_component: 0-100 based on flow rating
    
    Adjustments:
    - If grammar_error_rate > 8%: Cap fluency at 75 (poor grammar affects fluency perception)
    
    Args:
        wpm: Words per minute
        wpm_assessment: Assessment string
        filler_analysis: Dict from _analyze_fillers()
        flow_analysis: Dict from _analyze_sentence_flow()
        speech_type: Speech classification
        grammar_error_rate: Error rate from grammar analysis
        
    Returns:
        float: Score 0-100
    """
    # WPM component
    wpm_map = {
        "Excellent": 100,
        "Good": 85,
        "Slightly Fast": 75,
        "Slightly Slow": 70,
        "Too Fast": 60,
        "Too Slow": 50
    }
    wpm_component = wpm_map.get(wpm_assessment, 70)
    
    # Filler component
    filler_rate = filler_analysis["filler_rate"]
    filler_penalty = filler_rate * 15  # -15 points per 1% filler rate
    filler_component = max(0, 100 - filler_penalty)
    
    # Flow component
    flow_map = {
        "Excellent": 100,
        "Good": 80,
        "Needs Improvement": 60,
        "Insufficient data": 85  # Neutral
    }
    flow_component = flow_map.get(flow_analysis.get("flow_rating", "Good"), 80)
    
    # Calculate weighted score
    score = (wpm_component * 0.4) + (filler_component * 0.3) + (flow_component * 0.3)
    
    # GRAMMAR ADJUSTMENT: Cap if grammar is very poor
    if grammar_error_rate > 0.08:  # > 8% error rate
        score = min(score, 75)
    
    return round(max(0, min(100, score)), 2)
```

**Example:**
- WPM: 155 (Excellent) → 100 pts
- Filler Rate: 2% → 70 pts (100 - 2*15)
- Flow: Excellent → 100 pts
- **Score: (100 * 0.4) + (70 * 0.3) + (100 * 0.3) = 91**

## 13.3 Vocabulary Analysis Algorithm

### 13.3.1 Implementation

`modules/vocabulary_analysis.py` (192 lines)

**Purpose:** Assess vocabulary sophistication using word frequency data.

### 13.3.2 Word Classification by Frequency

```python
from wordfreq import zipf_frequency

def analyze_vocabulary(text, nlp_model):
    """
    Analyze vocabulary sophistication
    
    Uses Zipf frequency scale:
    - Zipf 8: Extremely common ("the", "is")
    - Zipf 6: Common ("time", "person")
    - Zipf 4: Academic ("paradigm", "synthesize")
    - Zipf 2: Rare ("onomatopoeia", "sesquipedalian")
    
    Classification:
    - Common: Zipf >= 5.5
    - Academic: 4.5 <= Zipf < 5.5
    - Advanced: Zipf < 4.5
    
    Args:
        text: Input text (string)
        nlp_model: spaCy model
        
    Returns:
        dict: Vocabulary analysis
    """
    doc = nlp_model(text)
    
    # Extract content words
    content_words = []
    for token in doc:
        if (token.pos_ in ["NOUN", "VERB", "ADJ", "ADV"] and
            not token.is_stop and
            not token.is_punct and
            len(token.text) > 1):
            content_words.append(token.lemma_.lower())
    
    if not content_words:
        return _return_safe_empty()
    
    # Calculate lexical diversity
    unique_words = set(content_words)
    lexical_diversity = len(unique_words) / len(content_words)
    
    # Classify words by frequency
    common_words = []
    academic_words = []
    advanced_words = []
    
    for word in unique_words:
        freq = zipf_frequency(word, "en")
        
        if freq >= 5.5:
            common_words.append(word)
        elif freq >= 4.5:
            academic_words.append(word)
        else:
            advanced_words.append(word)
    
    # Calculate percentages
    total = len(unique_words)
    common_pct = (len(common_words) / total * 100) if total > 0 else 0
    academic_pct = (len(academic_words) / total * 100) if total > 0 else 0
    advanced_pct = (len(advanced_words) / total * 100) if total > 0 else 0
    
    # Sample sophisticated words
    sophisticated = academic_words + advanced_words
    sophisticated_sample = ", ".join(sophisticated[:10]) if sophisticated else "None"
    
    return {
        "lexical_diversity": round(lexical_diversity, 3),
        "total_content_words": len(content_words),
        "unique_content_words": len(unique_words),
        "common_count": len(common_words),
        "academic_count": len(academic_words),
        "advanced_count": len(advanced_words),
        "common_pct": round(common_pct, 2),
        "academic_pct": round(academic_pct, 2),
        "advanced_pct": round(advanced_pct, 2),
        "sophisticated_sample": sophisticated_sample
    }
```

**Example Word Classifications:**

| Word | Zipf Frequency | Category |
|------|----------------|----------|
| the | 7.8 | Common |
| time | 6.2 | Common |
| important | 5.7 | Common |
| innovation | 4.8 | Academic |
| paradigm | 4.3 | Advanced |
| synthesize | 4.0 | Advanced |
| sesquipedalian | 2.1 | Advanced |

### 13.3.3 Vocabulary Score Calculation

```python
def calculate_vocabulary_score(analysis):
    """
    Calculate vocabulary sophistication score
    
    Formula:
    score = (lexical_diversity * 40) + (academic_pct * 0.5) + (advanced_pct * 1.0)
    
    Capped at 100
    
    Explanation:
    - Lexical diversity (0-1) contributes up to 40 points
    - Academic words: 0.5 points per percentage point (max ~50 points if 100% academic)
    - Advanced words: 1.0 point per percentage point (max 100 points if 100% advanced)
    
    Typical scores:
    - Basic vocabulary: 20-40
    - Good vocabulary: 40-60
    - Advanced vocabulary: 60-80
    - Exceptional vocabulary: 80-100
    
    Args:
        analysis: Dict from analyze_vocabulary()
        
    Returns:
        float: Score 0-100
    """
    lexical_diversity = analysis.get("lexical_diversity", 0)
    academic_pct = analysis.get("academic_pct", 0)
    advanced_pct = analysis.get("advanced_pct", 0)
    
    score = (lexical_diversity * 40) + (academic_pct * 0.5) + (advanced_pct * 1.0)
    
    return min(100, round(score, 2))
```

**Examples:**
- diversity=0.5, academic=20%, advanced=5% → score = 20 + 10 + 5 = 35
- diversity=0.7, academic=30%, advanced=10% → score = 28 + 15 + 10 = 53
- diversity=0.8, academic=40%, advanced=20% → score = 32 + 20 + 20 = 72

### 13.3.4 Vocabulary Capping Logic

**Purpose:** Prevent unrealistic high vocabulary scores when grammar is poor.

**Rationale:** If someone makes many grammar errors, they likely don't have advanced vocabulary mastery even if using sophisticated words (may be memorized or used incorrectly).

```python
# Applied in app.py after vocabulary calculation
vocabulary_score = calculate_vocabulary_score(vocabulary_analysis)
grammar_error_rate = grammar_analysis.get("error_rate", 0)

# VOCABULARY CAPPING
if grammar_error_rate > 0.05 and vocabulary_score > 85:
    vocabulary_score = 85
    # Prevent scores like "grammar: 65, vocabulary: 92" (unrealistic combination)
```

**Trigger:** Grammar error rate > 5% AND vocabulary score > 85  
**Action:** Cap vocabulary score at 85

## 13.4 Rhetorical Device Detection

### 13.4.1 RhetoricalDeviceDetector Class

`modules/rhetoric.py` (294 lines)

**Purpose:** Detect persuasive and stylistic devices in speech.

### 13.4.2 Device Types

#### A. Anaphora (Repetition at Sentence Start)

```python
def _detect_anaphora(self, doc):
    """
    Detect repetition of words/phrases at the beginning of consecutive sentences
    
    Example:
    "We shall fight on the beaches. We shall fight on the landing grounds. 
     We shall fight in the fields."
    
    Args:
        doc: spaCy Doc object
        
    Returns:
        list: [{"type": "anaphora", "repeated": str, "count": int}, ...]
    """
    sentences = list(doc.sents)
    anaphoras = []
    
    for i in range(len(sentences) - 1):
        sent1 = sentences[i]
        sent2 = sentences[i + 1]
        
        # Get first 2-3 words of each sentence
        words1 = [t.text.lower() for t in sent1 if not t.is_punct][:3]
        words2 = [t.text.lower() for t in sent2 if not t.is_punct][:3]
        
        if not words1 or not words2:
            continue
        
        # Check for repetition
        if words1[0] == words2[0]:  # First word repeats
            repeated = words1[0]
            
            # Check if more consecutive sentences repeat this
            count = 2
            for j in range(i + 2, len(sentences)):
                wordsJ = [t.text.lower() for t in sentences[j] if not t.is_punct][:3]
                if wordsJ and wordsJ[0] == repeated:
                    count += 1
                else:
                    break
            
            if count >= 2:  # At least 2 repetitions
                anaphoras.append({
                    "type": "anaphora",
                    "repeated": repeated,
                    "count": count,
                    "example": sent1.text
                })
    
    return anaphoras
```

#### B. Epistrophe (Repetition at Sentence End)

```python
def _detect_epistrophe(self, doc):
    """
    Detect repetition at the end of consecutive sentences
    
    Example:
    "Government of the people, by the people, for the people."
    
    Returns:
        list: Device dicts
    """
    sentences = list(doc.sents)
    epistrophes = []
    
    for i in range(len(sentences) - 1):
        sent1 = sentences[i]
        sent2 = sentences[i + 1]
        
        # Get last 2-3 words (excluding punctuation)
        words1 = [t.text.lower() for t in sent1 if not t.is_punct]
        words2 = [t.text.lower() for t in sent2 if not t.is_punct]
        
        if len(words1) < 1 or len(words2) < 1:
            continue
        
        # Check last word
        if words1[-1] == words2[-1]:
            repeated = words1[-1]
            
            # Count consecutive repetitions
            count = 2
            for j in range(i + 2, len(sentences)):
                wordsJ = [t.text.lower() for t in sentences[j] if not t.is_punct]
                if wordsJ and wordsJ[-1] == repeated:
                    count += 1
                else:
                    break
            
            if count >= 2:
                epistrophes.append({
                    "type": "epistrophe",
                    "repeated": repeated,
                    "count": count
                })
    
    return epistrophes
```

#### C. Tricolon (Groups of Three)

```python
def _detect_tricolon(self, doc):
    """
    Detect groups of three parallel elements
    
    Example:
    "Life, liberty, and the pursuit of happiness."
    "Veni, vidi, vici." (I came, I saw, I conquered)
    
    Returns:
        list: Device dicts
    """
    sentences = list(doc.sents)
    tricolons = []
    
    for sent in sentences:
        # Look for list markers (commas/and)
        text = sent.text
        
        # Pattern: X, Y, and Z
        if text.count(",") >= 2 and " and " in text.lower():
            # Potential tricolon
            parts = [p.strip() for p in text.replace(" and ", ",").split(",")]
            
            if len(parts) == 3:
                # Check if parts are similar length (parallelism indicator)
                lengths = [len(p.split()) for p in parts]
                avg_len = sum(lengths) / 3
                
                # If all parts within 50% of average, likely parallel
                if all(abs(l - avg_len) / avg_len < 0.5 for l in lengths):
                    tricolons.append({
                        "type": "tricolon",
                        "elements": parts,
                        "example": text
                    })
    
    return tricolons
```

#### D. Rhetorical Questions

```python
def _detect_rhetorical_questions(self, doc):
    """
    Detect questions (sentences ending with ?)
    
    Rhetorical questions don't expect an answer, used for emphasis
    
    Returns:
        list: Device dicts
    """
    questions = []
    
    for sent in doc.sents:
        if sent.text.strip().endswith("?"):
            questions.append({
                "type": "rhetorical_question",
                "text": sent.text.strip()
            })
    
    return questions
```

### 13.4.3 Persuasive Score Calculation

```python
def _calculate_persuasive_score(self, devices):
    """
    Calculate persuasiveness score based on detected devices
    
    Scoring:
    - Anaphora: +15 points per occurrence (max 30)
    - Epistrophe: +15 points per occurrence (max 30)
    - Parallelism: +10 points per occurrence (max 20)
    - Tricolon: +20 points (powerful device)
    - Rhetorical Questions: +5 points each (max 15)
    - Repetition: +5 points per repeated phrase (max 10)
    
    Total max: 100 (before clamping)
    
    Args:
        devices: Dict with device counts
        
    Returns:
        float: Score 0-100
    """
    score = 0
    
    # Anaphora (max 30)
    score += min(30, devices.get("anaphora_count", 0) * 15)
    
    # Epistrophe (max 30)
    score += min(30, devices.get("epistrophe_count", 0) * 15)
    
    # Parallelism (max 20)
    score += min(20, devices.get("parallelism_count", 0) * 10)
    
    # Tricolon (max 20)
    score += min(20, devices.get("tricolon_count", 0) * 20)
    
    # Rhetorical questions (max 15)
    score += min(15, devices.get("rhetorical_questions", 0) * 5)
    
    # Repetition (max 10)
    score += min(10, devices.get("repetition_count", 0) * 5)
    
    # Emotional appeals (max 10)
    score += min(10, devices.get("emotional_appeals", 0) * 5)
    
    return min(100, round(score, 2))
```

## 13.5 Speech Type Classification

### 13.5.1 SpeechTypeClassifier Class

`modules/ml_classifier.py` (260 lines)

**Purpose:** Classify speech into categories for context-aware analysis.

**Categories:**
1. **Persuasive**: Arguments, sales pitches, political speeches
2. **Informative**: Lectures, tutorials, presentations
3. **Conversational**: Casual talks, interviews
4. **Storytelling**: Narratives, anecdotes

### 13.5.2 Classification Algorithm

```python
def classify(self, transcript):
    """
    Classify speech type using keyword/pattern matching
    
    Method:
    1. Calculate score for each type based on keyword presence
    2. Analyze linguistic features (question frequency, imperative sentences)
    3. Return type with highest score
    
    Args:
        transcript: Text string
        
    Returns:
        str: "persuasive" | "informative" | "conversational" | "storytelling"
    """
    text_lower = transcript.lower()
    
    # Calculate score for each type
    scores = {
        "persuasive": self._calculate_type_score(text_lower, "persuasive"),
        "informative": self._calculate_type_score(text_lower, "informative"),
        "conversational": self._calculate_type_score(text_lower, "conversational"),
        "storytelling": self._calculate_type_score(text_lower, "storytelling")
    }
    
    # Return highest scoring type
    return max(scores, key=scores.get)

def _calculate_type_score(self, text, type_name):
    """
    Calculate score for a specific speech type
    
    Keyword Sets:
    - Persuasive: "should", "must", "believe", "important", "convince"
    - Informative: "explain", "define", "demonstrate", "understand", "learn"
    - Conversational: "I think", "you know", "like", high personal pronoun usage
    - Storytelling: "once", "then", "suddenly", "finally", past tense verbs
    
    Args:
        text: Lowercased text
        type_name: Type to score
        
    Returns:
        float: Score (higher = more likely)
    """
    keyword_sets = {
        "persuasive": {
            "should", "must", "need to", "have to", "believe", "think",
            "important", "critical", "essential", "convince", "agree",
            "support", "vote", "buy", "join", "act now"
        },
        "informative": {
            "explain", "define", "demonstrate", "understand", "learn",
            "know", "concept", "theory", "method", "process", "step",
            "first", "second", "finally", "in conclusion", "summary"
        },
        "conversational": {
            "i think", "you know", "like", "so", "basically", "actually",
            "i mean", "kind of", "sort of", "right", "okay"
        },
        "storytelling": {
            "once", "then", "suddenly", "finally", "after", "before",
            "when", "while", "remembered", "said", "told", "went",
            "came", "saw", "heard"
        }
    }
    
    keywords = keyword_sets.get(type_name, set())
    
    # Count keyword occurrences
    score = sum(text.count(keyword) for keyword in keywords)
    
    # Additional features
    if type_name == "conversational":
        # High use of personal pronouns
        personal_pronouns = text.count(" i ") + text.count(" you ") + text.count(" we ")
        score += personal_pronouns * 0.5
    
    elif type_name == "storytelling":
        # Past tense indicators
        past_indicators = text.count("ed ") + text.count(" was ") + text.count(" were ")
        score += past_indicators * 0.3
    
    return score
```

**Example:**
- "Today I want to explain the concept of innovation..." → **Informative**
- "We must act now to support this critical initiative..." → **Persuasive**
- "So like, I was thinking you know..." → **Conversational**
- "Once upon a time, there was..." → **Storytelling**

---

# 14. LLM Integration

## 14.1 LLM Provider Configuration

### 14.1.1 Configuration Settings

`config.py` - Lines 180-244

```python
# === LLM CONFIGURATION ===

LLM_ENABLED = True  # Set False to disable LLM layer (deterministic-only mode)

# Provider Selection
LLM_PROVIDER = "groq"  # "groq" | "openai" | "anthropic"

# Model Configuration
LLM_MODELS = {
    "groq": {
        "primary": "llama-3.3-70b-versatile",  # Main model (fast, accurate)
        "fallback": "llama-3.1-8b-instant"     # Backup if primary fails
    },
    "openai": {
        "primary": "gpt-4o-mini",
        "fallback": "gpt-3.5-turbo"
    },
    "anthropic": {
        "primary": "claude-3-haiku-20240307",
        "fallback": "claude-3-haiku-20240307"  # Same (no cheaper option)
    }
}

# API Keys (loaded from environment variables)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# LLM Parameters
LLM_TEMPERATURE = 0.3  # Low temperature for consistent, factual analysis
LLM_MAX_TOKENS = 1500  # Maximum response length
LLM_TIMEOUT = 15  # Timeout in seconds
LLM_MAX_RETRIES = 2  # Number of retry attempts on failure

# System Prompt
LLM_SYSTEM_PROMPT = """You are an expert speech evaluator analyzing spoken presentations.
You provide objective, constructive feedback on semantic coherence, clarity, and persuasiveness.
Return ONLY valid JSON without markdown formatting."""
```

### 14.1.2 Environment Variables

`.env file` (user-created):

```env
# LLM API Keys
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Security Note:** Never commit `.env` to version control. Add to `.gitignore`.

## 14.2 LLMAnalyzer Implementation

### 14.2.1 Class Structure

`modules/llm_analysis.py` (411 lines)

```python
"""
LLM Semantic Analysis Module
Provides Layer 2 semantic understanding using Groq/OpenAI/Anthropic
"""

import os
import json
import time
import requests
from groq import Groq
import openai
import anthropic
import config


class LLMAnalyzer:
    def __init__(self):
        """
        Initialize LLM client based on config
        """
        self.provider = config.LLM_PROVIDER
        self.enabled = config.LLM_ENABLED
        
        if not self.enabled:
            print("LLM analysis disabled")
            return
        
        # Initialize client
        if self.provider == "groq":
            api_key = config.GROQ_API_KEY
            if not api_key:
                print("WARNING: GROQ_API_KEY not set. LLM analysis will be skipped.")
                self.enabled = False
                return
            self.client = Groq(api_key=api_key)
            self.models = config.LLM_MODELS["groq"]
            
        elif self.provider == "openai":
            api_key = config.OPENAI_API_KEY
            if not api_key:
                print("WARNING: OPENAI_API_KEY not set.")
                self.enabled = False
                return
            openai.api_key = api_key
            self.models = config.LLM_MODELS["openai"]
            
        elif self.provider == "anthropic":
            api_key = config.ANTHROPIC_API_KEY
            if not api_key:
                print("WARNING: ANTHROPIC_API_KEY not set.")
                self.enabled = False
                return
            self.client = anthropic.Anthropic(api_key=api_key)
            self.models = config.LLM_MODELS["anthropic"]
        
        print(f"LLM Analyzer initialized: {self.provider}")
    
    def analyze(self, transcript, deterministic_metrics):
        """
        Perform semantic analysis using LLM
        
        Args:
            transcript: Cleaned transcript text
            deterministic_metrics: Dict with Layer 1 results
            
        Returns:
            dict: {
                "available": bool,
                "scores": {
                    "coherence_score": float,
                    "semantic_grammar_score": float,
                    "clarity_score": float,
                    "argument_strength": float,
                    "naturalness_score": float
                },
                "insights": {
                    "summary_feedback": str,
                    "strengths": [str, ...],
                    "weaknesses": [str, ...]
                },
                "provider": str,
                "model": str
            }
        """
        if not self.enabled:
            return self._get_fallback_response("LLM disabled")
        
        try:
            # Build prompt
            prompt = self._build_prompt(transcript, deterministic_metrics)
            
            # Call LLM with retry logic
            for attempt in range(config.LLM_MAX_RETRIES + 1):
                try:
                    response_text = self._call_llm(prompt)
                    
                    # Parse response
                    result = self._parse_response(response_text)
                    
                    # Add metadata
                    result["available"] = True
                    result["provider"] = self.provider
                    result["model"] = self.models["primary"]
                    
                    return result
                
                except Exception as e:
                    print(f"LLM attempt {attempt + 1} failed: {str(e)}")
                    
                    if attempt < config.LLM_MAX_RETRIES:
                        # Exponential backoff
                        time.sleep(2 ** attempt)
                        continue
                    else:
                        # All retries exhausted
                        return self._get_fallback_response(f"LLM failed after {config.LLM_MAX_RETRIES + 1} attempts")
        
        except Exception as e:
            print(f"LLM analysis error: {str(e)}")
            return self._get_fallback_response(str(e))
```

### 14.2.2 Prompt Construction

**EXACT PROMPT TEMPLATE** (as retrieved from source code):

```python
def _build_prompt(self, transcript, deterministic_metrics):
    """
    Build structured prompt for LLM
    
    Args:
        transcript: Speech text
        deterministic_metrics: Layer 1 analysis results
        
    Returns:
        str: Complete prompt
    """
    # Extract key metrics
    grammar_score = deterministic_metrics.get("grammar_score", 0)
    vocabulary_score = deterministic_metrics.get("vocabulary_score", 0)
    fluency_score = deterministic_metrics.get("fluency_score", 0)
    wpm = deterministic_metrics.get("wpm", 0)
    structural_errors = deterministic_metrics.get("structural_errors", 0)
    
    prompt = f"""You are an expert speech evaluator. Analyze the following speech transcript for semantic quality.

**Transcript:**
{transcript}

**Context from Rule-Based Analysis:**
- Grammar Score: {grammar_score}/100
- Vocabulary Score: {vocabulary_score}/100
- Fluency Score: {fluency_score}/100
- Speaking Rate: {wpm} WPM
- Structural Errors: {structural_errors}

**Your Task:**
Evaluate the speech on the following 5 dimensions. Return scores on a 0-100 scale.

1. **coherence_score** (0-100): How logically organized is the speech? Are ideas connected well?

2. **semantic_grammar_score** (0-100): Beyond surface grammar, does the speech make semantic sense? Are there awkward phrasings or unclear constructions?

3. **clarity_score** (0-100): How clear and understandable is the message? Is the language precise?

4. **argument_strength** (0-100): How persuasive and well-reasoned are the arguments (if any)?

5. **naturalness_score** (0-100): Does the speech sound natural and conversational (not robotic or overly formal)?

**CRITICAL INSTRUCTIONS:**
- Return ONLY the JSON structure below
- No markdown code blocks (no ```json```)
- No explanatory text before or after the JSON
- Ensure valid JSON syntax

**Required JSON Format:**
{{
    "coherence_score": <number>,
    "semantic_grammar_score": <number>,
    "clarity_score": <number>,
    "argument_strength": <number>,
    "naturalness_score": <number>,
    "summary_feedback": "<brief summary of strengths and weaknesses>",
    "strengths": ["<strength 1>", "<strength 2>"],
    "weaknesses": ["<weakness 1>", "<weakness 2>"]
}}
"""
    
    return prompt
```

**Prompt Breakdown:**

1. **Role Definition**: "You are an expert speech evaluator"
2. **Input Data**: Transcript + deterministic metrics (context)
3. **Task Definition**: Evaluate on 5 dimensions
4. **Dimension Descriptions**: Clear explanations for each score
5. **Critical Instructions**: Enforce JSON-only output (no markdown)
6. **JSON Schema**: Exact structure expected

**Why Include Deterministic Metrics?**
- Provides context to LLM (e.g., "grammar score is already 90, focus on semantic issues")
- Helps LLM avoid redundant analysis
- Enables smarter fusion decisions

### 14.2.3 LLM API Calls

#### A. Groq API Call

```python
def _call_groq(self, prompt):
    """
    Call Groq API (primary and fallback models)
    
    Args:
        prompt: Constructed prompt string
        
    Returns:
        str: API response text
        
    Raises:
        Exception: If both primary and fallback fail
    """
    try:
        # Try primary model first
        print(f"Calling Groq API (model: {self.models['primary']})...")
        
        response = self.client.chat.completions.create(
            model=self.models["primary"],
            messages=[
                {
                    "role": "system",
                    "content": config.LLM_SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=config.LLM_TEMPERATURE,
            max_tokens=config.LLM_MAX_TOKENS,
            timeout=config.LLM_TIMEOUT
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Primary model failed: {str(e)}")
        
        # Try fallback model
        try:
            print(f"Trying fallback model: {self.models['fallback']}...")
            
            response = self.client.chat.completions.create(
                model=self.models["fallback"],
                messages=[
                    {"role": "system", "content": config.LLM_SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=config.LLM_TEMPERATURE,
                max_tokens=config.LLM_MAX_TOKENS,
                timeout=config.LLM_TIMEOUT
            )
            
            return response.choices[0].message.content
        
        except Exception as e2:
            raise Exception(f"Both Groq models failed. Primary: {str(e)}, Fallback: {str(e2)}")
```

**Error Handling:**
- Try primary model (llama-3.3-70b-versatile)
- On failure, try fallback model (llama-3.1-8b-instant)
- If both fail, raise exception (triggers retry logic in `analyze()`)

#### B. OpenAI API Call

```python
def _call_openai_compatible(self, prompt):
    """
    Call OpenAI API
    
    Returns:
        str: API response text
    """
    try:
        response = openai.ChatCompletion.create(
            model=self.models["primary"],
            messages=[
                {"role": "system", "content": config.LLM_SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=config.LLM_TEMPERATURE,
            max_tokens=config.LLM_MAX_TOKENS,
            timeout=config.LLM_TIMEOUT
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        # Try fallback model
        response = openai.ChatCompletion.create(
            model=self.models["fallback"],
            messages=[
                {"role": "system", "content": config.LLM_SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=config.LLM_TEMPERATURE,
            max_tokens=config.LLM_MAX_TOKENS
        )
        
        return response.choices[0].message.content
```

#### C. Anthropic API Call

```python
def _call_anthropic(self, prompt):
    """
    Call Anthropic Claude API
    
    Returns:
        str: API response text
    """
    try:
        response = self.client.messages.create(
            model=self.models["primary"],
            max_tokens=config.LLM_MAX_TOKENS,
            temperature=config.LLM_TEMPERATURE,
            system=config.LLM_SYSTEM_PROMPT,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.content[0].text
    
    except Exception:
        # Try fallback
        response = self.client.messages.create(
            model=self.models["fallback"],
            max_tokens=config.LLM_MAX_TOKENS,
            temperature=config.LLM_TEMPERATURE,
            system=config.LLM_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.content[0].text
```

### 14.2.4 Response Parsing

```python
def _parse_response(self, response_text):
    """
    Parse LLM response into structured dict
    
    Expected JSON:
    {
        "coherence_score": float,
        "semantic_grammar_score": float,
        "clarity_score": float,
        "argument_strength": float,
        "naturalness_score": float,
        "summary_feedback": str,
        "strengths": [str, ...],
        "weaknesses": [str, ...]
    }
    
    Args:
        response_text: Raw LLM response (string)
        
    Returns:
        dict: Parsed and validated response
        
    Raises:
        Exception: If parsing fails or JSON invalid
    """
    try:
        # Remove markdown code blocks if present (despite instructions)
        cleaned = response_text.strip()
        
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]  # Remove ```json
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]  # Remove ```
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]  # Remove trailing ```
        
        cleaned = cleaned.strip()
        
        # Parse JSON
        data = json.loads(cleaned)
        
        # Validate required fields
        required_scores = [
            "coherence_score",
            "semantic_grammar_score",
            "clarity_score",
            "argument_strength",
            "naturalness_score"
        ]
        
        for field in required_scores:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
            
            # Clamp to 0-100
            data[field] = max(0, min(100, float(data[field])))
        
        # Organize into scores and insights
        result = {
            "scores": {
                "coherence_score": data["coherence_score"],
                "semantic_grammar_score": data["semantic_grammar_score"],
                "clarity_score": data["clarity_score"],
                "argument_strength": data["argument_strength"],
                "naturalness_score": data["naturalness_score"]
            },
            "insights": {
                "summary_feedback": data.get("summary_feedback", "No feedback provided"),
                "strengths": data.get("strengths", []),
                "weaknesses": data.get("weaknesses", [])
            }
        }
        
        return result
    
    except json.JSONDecodeError as e:
        raise Exception(f"Failed to parse JSON: {str(e)}\nResponse: {response_text[:200]}")
    except Exception as e:
        raise Exception(f"Response parsing error: {str(e)}")
```

**Error Handling:**
- Strip markdown code blocks (common LLM mistake)
- Validate presence of all required fields
- Clamp scores to [0, 100] range
- Provide detailed error messages with response preview

### 14.2.5 Fallback Response

```python
def _get_fallback_response(self, reason):
    """
    Return neutral response when LLM unavailable
    
    Args:
        reason: Why LLM failed (string)
        
    Returns:
        dict: Neutral LLM analysis structure
    """
    print(f"LLM analysis unavailable: {reason}")
    
    return {
        "available": False,
        "reason": reason,
        "scores": {
            "coherence_score": 75,  # Neutral fallback
            "semantic_grammar_score": 75,
            "clarity_score": 75,
            "argument_strength": 75,
            "naturalness_score": 75
        },
        "insights": {
            "summary_feedback": "LLM analysis unavailable. Using deterministic analysis only.",
            "strengths": [],
            "weaknesses": []
        },
        "provider": "none",
        "model": "fallback"
    }
```

**Fallback Behavior:**
- Returns neutral scores (75/100)
- Sets `available: false`
- Fusion engine will use 100% deterministic weights when `available == false`

## 14.3 LLM Output Schema

### 14.3.1 Expected LLM Response

```json
{
  "coherence_score": 85,
  "semantic_grammar_score": 90,
  "clarity_score": 88,
  "argument_strength": 78,
  "naturalness_score": 92,
  "summary_feedback": "The speech demonstrates strong coherence and natural delivery. Arguments could be more evidence-based. Minor awkward phrasings detected.",
  "strengths": [
    "Excellent logical flow between ideas",
    "Natural conversational tone",
    "Clear main message"
  ],
  "weaknesses": [
    "Some arguments lack supporting evidence",
    "Occasional awkward phrasing in technical explanations"
  ]
}
```

### 14.3.2 Parsed Structure (in code)

```python
{
    "available": True,
    "provider": "groq",
    "model": "llama-3.3-70b-versatile",
    "scores": {
        "coherence_score": 85.0,
        "semantic_grammar_score": 90.0,
        "clarity_score": 88.0,
        "argument_strength": 78.0,
        "naturalness_score": 92.0
    },
    "insights": {
        "summary_feedback": "The speech demonstrates...",
        "strengths": ["Excellent logical flow...", "Natural conversational tone", ...],
        "weaknesses": ["Some arguments lack...", "Occasional awkward phrasing"]
    }
}
```

### 14.3.3 Score Interpretation

| Score Range | Interpretation |
|-------------|----------------|
| 90-100 | Excellent - Professional quality |
| 80-89 | Good - Minor improvements possible |
| 70-79 | Fair - Noticeable issues |
| 60-69 | Poor - Significant problems |
| 0-59 | Very Poor - Major flaws |

---

# 15. Hybrid Fusion Algorithm

## 15.1 FusionEngine Overview

### 15.1.1 Purpose

**Goal:** Intelligently combine deterministic (Layer 1) and LLM (Layer 2) scores to produce final scores for each domain.

**Why Fusion?**
- **Deterministic strengths**: Precise, explainable, no hallucinations
- **LLM strengths**: Semantic understanding, context awareness, holistic evaluation
- **Fusion}: Best of both worlds — precision + depth

**Key Innovation:** Anti-double-penalization logic prevents redundant penalties.

### 15.1.2 Fusion Weights

`config.py` - Lines 140-179

```python
# === FUSION WEIGHTS ===
# How deterministic and LLM scores are combined for each domain

FUSION_WEIGHTS = {
    "grammar": {
        "deterministic": 0.65,  # 65% weight on rule-based grammar
        "llm": 0.35             # 35% weight on semantic grammar
    },
    "vocabulary": {
        "deterministic": 0.75,  # 75% frequency-based
        "llm": 0.25             # 25% LLM proxy (argument strength)
    },
    "clarity": {
        "deterministic": 0.40,  # 40% structural coherence
        "llm": 0.60             # 60% semantic clarity (LLM better at this)
    },
    "fluency": {
        "deterministic": 0.80,  # 80% WPM + fillers (objective)
        "llm": 0.20             # 20% naturalness (subjective)
    },
    "persuasiveness": {
        "deterministic": 0.30,  # 30% rhetorical devices
        "llm": 0.70             # 70% argument strength (LLM better)
    },
    "confidence": {
        "deterministic": 1.0,   # 100% filler-based (no LLM component yet)
        "llm": 0.0
    }
}

# Fallback weights (when LLM unavailable)
FUSION_WEIGHTS_FALLBACK = {
    "grammar": {"deterministic": 1.0, "llm": 0.0},
    "vocabulary": {"deterministic": 1.0, "llm": 0.0},
    "clarity": {"deterministic": 1.0, "llm": 0.0},
    "fluency": {"deterministic": 1.0, "llm": 0.0},
    "persuasiveness": {"deterministic": 1.0, "llm": 0.0},
    "confidence": {"deterministic": 1.0, "llm": 0.0}
}
```

**Weight Rationale:**

| Domain | Det:LLM | Reasoning |
|--------|---------|-----------|
| Grammar | 65:35 | Rules are precise, but LLM catches semantic awkwardness |
| Vocabulary | 75:25 | Frequency is objective, LLM adds context-appropriateness |
| Clarity | 40:60 | LLM excels at understanding clarity from context |
| Fluency | 80:20 | WPM/fillers are measurable, LLM adds naturalness sense |
| Persuasiveness | 30:70 | LLM much better at judging argument quality |
| Confidence | 100:0 | Purely filler-based (could add LLM in future) |

## 15.2 Fusion Algorithm Implementation

### 15.2.1 FusionEngine Class

`modules/fusion_engine.py` (349 lines)

```python
"""
Fusion Engine - Layer 3
Combines deterministic and LLM scores with intelligent weight adjustment
"""

import config


class FusionEngine:
    def __init__(self):
        """Initialize fusion engine with configuration"""
        self.fusion_weights = config.FUSION_WEIGHTS
        self.fallback_weights = config.FUSION_WEIGHTS_FALLBACK
        self.domain_weights = config.DOMAIN_WEIGHTS
        self.grade_thresholds = config.GRADE_THRESHOLDS
    
    def fuse_scores(self, deterministic_results, llm_results):
        """
        Main fusion method
        
        Args:
            deterministic_results: Dict from HybridScoringSystem (Layer 1)
            llm_results: Dict from LLMAnalyzer (Layer 2)
            
        Returns:
            dict: {
                "overall_score": float,
                "grade": str,
                "fused_scores": {domain: float, ...},
                "llm_available": bool,
                "fusion_method": str,
                "breakdown": {...}
            }
        """
        # Check if LLM is available
        llm_available = llm_results.get("available", False)
        
        # Select weights
        if llm_available:
            weights = self._adjust_weights_for_context(
                deterministic_results,
                llm_results,
                self.fusion_weights
            )
            fusion_method = "hybrid"
        else:
            weights = self.fallback_weights
            fusion_method = "deterministic_only"
        
        # Fuse each domain
        fused_scores = self._calculate_fused_scores(
            deterministic_results,
            llm_results,
            weights,
            llm_available
        )
        
        # Calculate overall score
        overall_score = self._calculate_overall_score(fused_scores)
        
        # Determine grade
        grade = self._calculate_grade(overall_score)
        
        # Generate breakdown
        breakdown = self._generate_breakdown(
            deterministic_results,
            llm_results,
            fused_scores,
            weights
        )
        
        return {
            "overall_score": round(overall_score, 2),
            "grade": grade,
            "fused_scores": fused_scores,
            "llm_available": llm_available,
            "fusion_method": fusion_method,
            "breakdown": breakdown
        }
```

### 15.2.2 Anti-Double-Penalization Logic

**Problem:** Both deterministic and LLM layers might penalize the same error.

**Example:**
- Deterministic: Detects "can goes" error → Grammar score = 70
- LLM: Also notices awkward construction → Semantic grammar score = 65
- Naive fusion: (70×0.65) + (65×0.35) = 68.25 → **Double penalty!**

**Solution:** Adjust weights dynamically based on context.

```python
def _adjust_weights_for_context(self, deterministic, llm, base_weights):
    """
    Adjust fusion weights to prevent double penalization
    
    3 Rules:
    1. Grammar Collapse Protection
    2. Rhetorical Fragment Handling
    3. Vocabulary Inflation Detection
    
    Args:
        deterministic: Layer 1 results
        llm: Layer 2 results
        base_weights: Default fusion weights
        
    Returns:
        dict: Adjusted weights
    """
    adjusted = base_weights.copy()
    
    # Extract key metrics
    det_grammar = deterministic.get("grammar_score", 75)
    det_vocab = deterministic.get("vocabulary_score", 75)
    structural_errors = deterministic.get("structural_errors", 0)
    lexical_diversity = deterministic.get("lexical_diversity", 0.5)
    
    llm_scores = llm.get("scores", {})
    llm_coherence = llm_scores.get("coherence_score", 75)
    llm_semantic_grammar = llm_scores.get("semantic_grammar_score", 75)
    
    # === RULE 1: Grammar Collapse Protection ===
    # If deterministic grammar is very low, don't trust LLM as much
    # (Likely already heavily penalized by rules)
    if det_grammar < 30:
        adjusted["grammar"] = {
            "deterministic": 0.80,  # Increase trust in deterministic
            "llm": 0.20             # Decrease LLM weight
        }
        print("Adjusted: Grammar collapse detected, trusting deterministic more")
    
    # === RULE 2: Rhetorical Fragment Handling ===
    # If many structural errors BUT LLM coherence is high,
    # likely intentional rhetorical fragments — trust LLM more
    if structural_errors > 5 and llm_coherence > 70:
        adjusted["grammar"] = {
            "deterministic": 0.25,  # Decrease rule weight
            "llm": 0.75             # Increase LLM weight (understands intent)
        }
        print("Adjusted: Rhetorical speech detected, trusting LLM more for grammar")
    
    # === RULE 3: Vocabulary Inflation Detection ===
    # If vocab score is high BUT lexical diversity is low,
    # user might be repeating sophisticated words — trust LLM more
    if det_vocab > 80 and lexical_diversity < 0.4:
        adjusted["vocabulary"] = {
            "deterministic": 0.60,  # Decrease deterministic (may be inflated)
            "llm": 0.40             # Increase LLM (can detect repetition)
        }
        print("Adjusted: Low diversity + high vocab, trusting LLM more")
    
    return adjusted
```

**Examples:**

**Case 1: Severe Grammar Errors**
- Deterministic: Grammar = 25 (10+ errors)
- LLM: Semantic Grammar = 40 (also low)
- **Action**: Increase deterministic weight to 0.80 (rules are accurate, avoid stacking penalties)
- **Result**: Fused = (25×0.80) + (40×0.20) = 28 (appropriate low score)

**Case 2: Rhetorical Speech**
- Deterministic: Grammar = 60 (6 structural errors flagged as fragments)
- LLM: Coherence = 85 (understands it's intentional)
- **Action**: Increase LLM weight to 0.75 (LLM understands rhetorical intent)
- **Result**: Fused = (60×0.25) + (85×0.75) = 78.75 (corrects false positives)

**Case 3: Vocabulary Inflation**
- Deterministic: Vocabulary = 85 (uses words like "paradigm", "synthesize")
- Lexical Diversity = 0.35 (low — repeats same words)
- LLM: Can detect repetition
- **Action**: Increase LLM weight to 0.40
- **Result**: More balanced score (not inflated by repeated sophisticated words)

### 15.2.3 Score Fusion Calculation

```python
def _calculate_fused_scores(self, deterministic, llm, weights, llm_available):
    """
    Fuse scores for each domain
    
    Formula for each domain:
    fused_score = (det_score × w_det) + (llm_score × w_llm)
    
    Clamped to [0, 100]
    
    Args:
        deterministic: Layer 1 scores
        llm: Layer 2 scores
        weights: Adjusted fusion weights
        llm_available: bool
        
    Returns:
        dict: {domain: fused_score, ...}
    """
    fused = {}
    
    # === GRAMMAR ===
    det_grammar = deterministic.get("grammar_score", 75)
    llm_grammar = llm.get("scores", {}).get("semantic_grammar_score", 75) if llm_available else 75
    fused["grammar"] = self._fuse_score(det_grammar, llm_grammar, weights["grammar"])
    
    # === VOCABULARY ===
    det_vocab = deterministic.get("vocabulary_score", 75)
    # LLM doesn't directly measure vocab, use argument_strength as proxy
    llm_vocab_proxy = llm.get("scores", {}).get("argument_strength", 75) if llm_available else 75
    fused["vocabulary"] = self._fuse_score(det_vocab, llm_vocab_proxy, weights["vocabulary"])
    
    # === CLARITY ===
    det_clarity = deterministic.get("clarity_score", 75)
    llm_clarity = llm.get("scores", {}).get("clarity_score", 75) if llm_available else 75
    fused["clarity"] = self._fuse_score(det_clarity, llm_clarity, weights["clarity"])
    
    # === FLUENCY ===
    det_fluency = deterministic.get("fluency_score", 75)
    llm_naturalness = llm.get("scores", {}).get("naturalness_score", 75) if llm_available else 75
    fused["fluency"] = self._fuse_score(det_fluency, llm_naturalness, weights["fluency"])
    
    # === PERSUASIVENESS ===
    det_rhetoric = deterministic.get("rhetorical_score", 0)
    llm_argument = llm.get("scores", {}).get("argument_strength", 75) if llm_available else 75
    fused["persuasiveness"] = self._fuse_score(det_rhetoric, llm_argument, weights["persuasiveness"])
    
    # === CONFIDENCE ===
    det_confidence = deterministic.get("confidence_score", 75)
    fused["confidence"] = det_confidence  # No LLM component
    
    return fused

def _fuse_score(self, det_score, llm_score, weight_dict):
    """
    Weighted average of two scores
    
    Formula:
    fused = (det_score × w_det) + (llm_score × w_llm)
    
    Args:
        det_score: Deterministic score (0-100)
        llm_score: LLM score (0-100)
        weight_dict: {"deterministic": float, "llm": float}
        
    Returns:
        float: Fused score (0-100)
    """
    w_det = weight_dict["deterministic"]
    w_llm = weight_dict["llm"]
    
    fused = (det_score * w_det) + (llm_score * w_llm)
    
    return max(0, min(100, round(fused, 2)))
```

**Example Calculation:**

**Grammar Fusion:**
- Deterministic: 75
- LLM: 80
- Weights: 0.65 / 0.35
- **Fused: (75 × 0.65) + (80 × 0.35) = 48.75 + 28 = 76.75**

**Clarity Fusion:**
- Deterministic: 70
- LLM: 85
- Weights: 0.40 / 0.60
- **Fused: (70 × 0.40) + (85 × 0.60) = 28 + 51 = 79**

### 15.2.4 Overall Score Calculation

```python
def _calculate_overall_score(self, fused_scores):
    """
    Calculate weighted overall score from domain scores
    
    Formula:
    overall = (grammar × 0.30) +
              (fluency × 0.20) +
              (vocabulary × 0.20) +
              (clarity × 0.15) +
              (confidence × 0.15)
    
    Persuasiveness is optional (not included in overall by default)
    
    Args:
        fused_scores: Dict of fused domain scores
        
    Returns:
        float: Overall score (0-100)
    """
    weights = self.domain_weights
    
    overall = (
        (fused_scores.get("grammar", 75) * weights["grammar"]) +
        (fused_scores.get("fluency", 75) * weights["fluency"]) +
        (fused_scores.get("vocabulary", 75) * weights["vocabulary"]) +
        (fused_scores.get("clarity", 75) * weights["clarity"]) +
        (fused_scores.get("confidence", 75) * weights["confidence"])
    )
    
    return round(overall, 2)
```

**Domain Weights (from config):**

```python
DOMAIN_WEIGHTS = {
    "grammar": 0.30,      # 30%
    "fluency": 0.20,      # 20%
    "vocabulary": 0.20,   # 20%
    "clarity": 0.15,      # 15%
    "confidence": 0.15    # 15%
    # persuasiveness not included in overall (tracked separately)
}
```

**Example:**
- Grammar: 76.75
- Fluency: 85
- Vocabulary: 70
- Clarity: 79
- Confidence: 80

**Overall:**
= (76.75 × 0.30) + (85 × 0.20) + (70 × 0.20) + (79 × 0.15) + (80 × 0.15)
= 23.03 + 17 + 14 + 11.85 + 12
= **77.88**

### 15.2.5 Grade Assignment

```python
def _calculate_grade(self, overall_score):
    """
    Assign letter grade based on score
    
    Thresholds from config:
    - A: 90+
    - B: 80-89
    - C: 70-79
    - D: 60-69
    - E: 0-59
    
    Args:
        overall_score: Float 0-100
        
    Returns:
        str: "A" | "B" | "C" | "D" | "E"
    """
    thresholds = sorted(self.grade_thresholds.items(), key=lambda x: x[1], reverse=True)
    
    for grade, threshold in thresholds:
        if overall_score >= threshold:
            return grade
    
    return "E"  # Fallback
```

**Grade Thresholds (from config):**

```python
GRADE_THRESHOLDS = {
    "A": 90,
    "B": 80,
    "C": 70,
    "D": 60,
    "E": 0
}
```

## 15.3 Fusion Examples

### 15.3.1 Example 1: High-Quality Speech

**Deterministic Scores:**
- Grammar: 95 (1 minor error)
- Fluency: 90 (165 WPM, 1% fillers)
- Vocabulary: 80 (good diversity, some academic words)
- Clarity: 85 (well-structured)
- Rhetoric: 40 (some devices)

**LLM Scores:**
- Semantic Grammar: 92
- Clarity: 95
- Argument Strength: 88
- Naturalness: 94

**Fusion (standard weights, no adjustments):**
- Grammar: (95×0.65) + (92×0.35) = 61.75 + 32.2 = **93.95**
- Fluency: (90×0.80) + (94×0.20) = 72 + 18.8 = **90.80**
- Vocabulary: (80×0.75) + (88×0.25) = 60 + 22 = **82.00**
- Clarity: (85×0.40) + (95×0.60) = 34 + 57 = **91.00**
- Confidence: **90** (deterministic only)

**Overall:**
= (93.95×0.30) + (90.80×0.20) + (82×0.20) + (91×0.15) + (90×0.15)
= 28.19 + 18.16 + 16.4 + 13.65 + 13.5
= **89.90** → **Grade: B+**

### 15.3.2 Example 2: Rhetorical Speech (Adjustment Triggered)

**Deterministic Scores:**
- Grammar: 60 (8 structural errors flagged as fragments)
- Fluency: 75 (good WPM, moderate fillers)
- Vocabulary: 85

**LLM Scores:**
- Semantic Grammar: 90 (understands rhetorical style)
- Coherence: 92 (high — detects intentional structure)
- Clarity: 88

**Adjustment Triggered:** 8 structural errors + coherence 92 > 70
→ **Grammar weights adjusted to 0.25 deterministic / 0.75 LLM**

**Fusion:**
- Grammar: (60×0.25) + (90×0.75) = 15 + 67.5 = **82.50** (corrected from false positives)
- Fluency: (75×0.80) + (85×0.20) = **77.00**
- Vocabulary: **85** (standard fusion)
- Clarity: (75×0.40) + (88×0.60) = **82.80**

**Overall: ~81** → **Grade: B**

**Without Adjustment:**
- Grammar: (60×0.65) + (90×0.35) = 39 + 31.5 = **70.50**
- **Overall: ~76** → **Grade: C**

**Impact:** Adjustment corrects for false positives, raising grade from C to B.

---

# 16. Database Design

## 16.1 Current Implementation: Stateless Architecture

**Design Decision:** The current system (v3.4) operates as a **stateless analysis service** with no persistent database storage. This design choice provides:

- **Simplicity**: No database setup or maintenance
- **Privacy**: No user data retained after analysis
- **Scalability**: Easier horizontal scaling (no shared state)
- **Security**: No data breach risk (ephemeral processing)

### 16.1.1 Data Storage Pattern

```
Request Lifecycle:
1. Client uploads audio → Saved to /uploads (temporary)
2. System processes → Results in memory
3. Response sent → Results sent to client
4. Cleanup → File deleted from /uploads
5. No persistence → Analysis result not stored
```

### 16.1.2 Temporary File Management

**Location:** `./uploads/`

**File Lifecycle:**
```python
# File saved with unique timestamp
filename = f"{int(time.time())}_{secure_filename(file.filename)}"
file_path = UPLOAD_DIR / filename

# Processing occurs
result = analyze_audio(file_path)

# Cleanup (in try/finally block)
finally:
    try:
        os.remove(file_path)
    except:
        pass  # Fail silently if already deleted
```

**Retention:** 0 seconds (immediate deletion after processing)

## 16.2 Future Database Schema (Optional Enhancement)

If persistence is required in future versions, here's the recommended schema:

### 16.2.1 Relational Database Schema (PostgreSQL)

#### Table: `users`
```sql
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    account_status VARCHAR(20) DEFAULT 'active',
    subscription_tier VARCHAR(20) DEFAULT 'free',
    api_key VARCHAR(64) UNIQUE,
    CONSTRAINT chk_account_status CHECK (account_status IN ('active', 'suspended', 'deleted')),
    CONSTRAINT chk_subscription CHECK (subscription_tier IN ('free', 'pro', 'enterprise'))
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_api_key ON users(api_key);
```

#### Table: `analyses`
```sql
CREATE TABLE analyses (
    analysis_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Input metadata
    audio_filename VARCHAR(255),
    audio_duration FLOAT,
    audio_format VARCHAR(10),
    transcript_text TEXT,
    word_count INTEGER,
    speech_type VARCHAR(50),
    
    -- Analysis results
    overall_score FLOAT,
    grade VARCHAR(2),
    grammar_score FLOAT,
    fluency_score FLOAT,
    vocabulary_score FLOAT,
    clarity_score FLOAT,
    confidence_score FLOAT,
    persuasiveness_score FLOAT,
    
    -- Detailed metrics (stored as JSON)
    grammar_details JSONB,
    fluency_details JSONB,
    vocabulary_details JSONB,
    rhetoric_details JSONB,
    improvement_plan JSONB,
    
    -- Processing metadata
    processing_time_ms INTEGER,
    whisper_model_used VARCHAR(20),
    llm_enabled BOOLEAN,
    llm_provider VARCHAR(20),
    llm_model VARCHAR(50),
    analysis_version VARCHAR(10),
    
    -- Flags
    is_public BOOLEAN DEFAULT FALSE,
    is_deleted BOOLEAN DEFAULT FALSE,
    
    CONSTRAINT chk_scores CHECK (
        overall_score >= 0 AND overall_score <= 100 AND
        grammar_score >= 0 AND grammar_score <= 100 AND
        fluency_score >= 0 AND fluency_score <= 100 AND
        vocabulary_score >= 0 AND vocabulary_score <= 100 AND
        clarity_score >= 0 AND clarity_score <= 100 AND
        confidence_score >= 0 AND confidence_score <= 100
    )
);

CREATE INDEX idx_analyses_user_id ON analyses(user_id);
CREATE INDEX idx_analyses_created_at ON analyses(created_at DESC);
CREATE INDEX idx_analyses_speech_type ON analyses(speech_type);
```

#### Table: `error_logs`
```sql
CREATE TABLE error_logs (
    log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id) ON DELETE SET NULL,
    analysis_id UUID REFERENCES analyses(analysis_id) ON DELETE SET NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    error_type VARCHAR(100),
    error_message TEXT,
    stack_trace TEXT,
    request_payload JSONB,
    system_info JSONB,
    resolved BOOLEAN DEFAULT FALSE
);

CREATE INDEX idx_error_logs_timestamp ON error_logs(timestamp DESC);
```

### 16.2.2 JSON Field Schemas

**grammar_details:**
```json
{
  "error_count": 3,
  "error_rate": 0.0105,
  "structural_errors": 0,
  "verb_construction_errors": 2,
  "minor_errors": 1,
  "errors": [
    {
      "type": "verb_construction",
      "error": "should went",
      "suggestion": "should have gone",
      "context": "We should went to the meeting",
      "severity": "medium"
    }
  ]
}
```

---

# 17. API Contract Documentation

## 17.1 POST /analyze-speech

**Endpoint:** `/analyze-speech`  
**Method:** POST  
**Content-Type:** `multipart/form-data`

**Request Parameters:**
| Field | Type | Required | Constraints |
|-------|------|----------|-------------|
| file | File | Yes | Max 50MB, formats: WAV/MP3/M4A/OGG/WebM |

**Response (200 OK):**
```json
{
  "score": {
    "overall": 85.7,
    "grade": "B",
    "breakdown": {
      "grammar": {"score": 88.5, "contribution": 26.6},
      "fluency": {"score": 82.0, "contribution": 16.4},
      "vocabulary": {"score": 90.3, "contribution": 18.1},
      "clarity": {"score": 85.0, "contribution": 12.8},
      "confidence": {"score": 78.0, "contribution": 11.7}
    }
  },
  "metadata": {
    "speech_type": "persuasive",
    "duration": 120.5,
    "word_count": 285
  },
  "transcript": "...",
  "analysis": { /* detailed metrics */ },
  "improvement_plan": { /* suggestions */ }
}
```

**Error Responses:**
- **400**: `{"detail": "No audio file uploaded"}`
- **413**: `{"detail": "File size exceeds 50MB"}`
- **415**: `{"detail": "Unsupported audio format"}`
- **500**: `{"detail": "Error processing audio: <message>"}`

## 17.2 POST /analyze-text

**Endpoint:** `/analyze-text`  
**Method:** POST  
**Content-Type:** `application/json`

**Request Body:**
```json
{
  "text": "Speech transcript...",
  "duration": 120.5  // Optional, estimated if omitted
}
```

**Response:** Same structure as `/analyze-speech`

## 17.3 GET /health

**Endpoint:** `/health`  
**Method:** GET

**Response (200 OK):**
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "whisper_loaded": true,
  "spacy_loaded": true
}
```

---

# 18. Deployment Guide

## 18.1 Local Development Setup

### 18.1.1 Windows Setup

**Prerequisites:**
- Python 3.8+
- 4GB+ RAM (8GB recommended)
- 2GB free disk space

**Step 1: Clone Repository**
```powershell
git clone <repository-url>
cd AI-Service
```

**Step 2: Run Setup Script**
```powershell
.\setup.ps1
```

This script automatically:
1. Checks Python installation
2. Creates virtual environment
3. Installs dependencies
4. Downloads spaCy model
5. Creates uploads directory

**Step 3: Configure Environment (Optional)**

Create `.env` file:
```env
# LLM API Keys (optional)
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key

# Model Configuration
WHISPER_MODEL_SIZE=base
LLM_ENABLED=True
LLM_PROVIDER=groq
```

**Step 4: Start Server**
```powershell
.\venv\Scripts\Activate.ps1
python app.py
```

Server starts at: `http://localhost:8000`

### 18.1.2 Linux/Mac Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Create directories
mkdir uploads

# Configure environment
echo "GROQ_API_KEY=your_key" > .env

# Start server
python app.py
```

## 18.2 Production Deployment

### 18.2.1 Docker Deployment

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download spaCy model
RUN python -m spacy download en_core_web_sm

# Copy application
COPY . .

# Create uploads directory
RUN mkdir -p uploads

# Expose port
EXPOSE 8000

# Run application
CMD ["python", "app.py"]
```

**Build and Run:**
```bash
docker build -t speech-eval:latest .
docker run -d -p 8000:8000 \
  -e GROQ_API_KEY=your_key \
  -v $(pwd)/uploads:/app/uploads \
  --name speech-eval \
  speech-eval:latest
```

### 18.2.2 Cloud Deployment (AWS EC2)

**1. Launch Ubuntu 20.04 Instance:**
- Instance type: t3.medium (4GB RAM)
- Storage: 20GB
- Security group: Allow port 8000

**2. Connect and Install:**
```bash
ssh ubuntu@<instance-ip>

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3-pip python3-venv ffmpeg -y

# Clone project
git clone <repository-url>
cd AI-Service

# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Configure
nano .env  # Add API keys
```

**3. Create SystemD Service:**

`/etc/systemd/system/speech-eval.service`:
```ini
[Unit]
Description=Speech Evaluation API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/AI-Service
Environment="PATH=/home/ubuntu/AI-Service/venv/bin"
ExecStart=/home/ubuntu/AI-Service/venv/bin/python app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**4. Enable and Start:**
```bash
sudo systemctl enable speech-eval
sudo systemctl start speech-eval
sudo systemctl status speech-eval
```

**5. Setup Nginx Reverse Proxy:**

`/etc/nginx/sites-available/speech-eval`:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        
        # Increase timeouts for long-running requests
        proxy_read_timeout 300s;
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
        
        # Increase max body size for audio uploads
        client_max_body_size 50M;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/speech-eval /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 18.2.3 Environment Variables

**Required:**
- None (system works with defaults)

**Optional:**
```env
# LLM Configuration
GROQ_API_KEY=<groq_key>
OPENAI_API_KEY=<openai_key>
ANTHROPIC_API_KEY=<anthropic_key>

# Model Selection
WHISPER_MODEL_SIZE=base        # tiny, base, small, medium, large
SPACY_MODEL=en_core_web_sm     # sm, md, lg

# Server Configuration
HOST=0.0.0.0
PORT=8000
RELOAD=False

# LLM Settings
LLM_ENABLED=True
LLM_PROVIDER=groq              # groq, openai, anthropic
LLM_TIMEOUT=30
LLM_MAX_RETRIES=3
LLM_TEMPERATURE=0.3
LLM_MAX_TOKENS=800

# Analysis Configuration
MAX_AUDIO_DURATION=300         # seconds
MAX_FILE_SIZE_MB=50

# Feature Flags
DELETE_AFTER_PROCESSING=True
DEBUG_MODE=False
```

## 18.3 Performance Tuning

### 18.3.1 Model Size Selection

**For Low Resources (2-4GB RAM):**
```python
WHISPER_MODEL_SIZE = "tiny"
LLM_ENABLED = False
```

**For Balanced Performance (4-8GB RAM):**
```python
WHISPER_MODEL_SIZE = "base"
LLM_ENABLED = True
LLM_PROVIDER = "groq"  # Fastest LLM
```

**For High Accuracy (8GB+ RAM):**
```python
WHISPER_MODEL_SIZE = "medium"
LLM_ENABLED = True
LLM_PROVIDER = "openai"
```

### 18.3.2 Concurrent Request Handling

FastAPI automatically handles concurrency. For high load:

```python
# app.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        workers=4,  # Multiple worker processes
        limit_concurrency=10  # Max concurrent requests per worker
    )
```

---

# 19. Failure Handling Strategy

## 19.1 Whisper Transcription Failures

### 19.1.1 Failure Modes

1. **Model Not Loaded**
   - **Cause:** Insufficient RAM, model download failed
   - **Detection:** `transcriber.model is None`
   - **Response:** Return 503 Service Unavailable

2. **Audio File Corrupted**
   - **Cause:** Invalid audio format, file corrupted during upload
   - **Detection:** Exception in `transcribe()` method
   - **Response:** Return 400 Bad Request with error details

3. **Transcription Timeout**
   - **Cause:** Very long audio file
   - **Detection:** Processing time > threshold
   - **Response:** Return 408 Request Timeout

### 19.1.2 Implementation

```python
@app.post("/analyze-speech")
async def analyze_speech(file: UploadFile = File(...)):
    try:
        # Check model loaded
        if transcriber.model is None:
            raise HTTPException(
                status_code=503,
                detail="Whisper model not loaded. Please wait and try again."
            )
        
        # Transcribe with timeout
        transcription_result = transcriber.transcribe(file_path)
        
    except Exception as e:
        # Log error
        logger.error(f"Transcription failed: {str(e)}")
        
        # Clean up
        if os.path.exists(file_path):
            os.remove(file_path)
        
        # Return error
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(e)}"
        )
```

## 19.2 LLM API Failures

### 19.2.1 Failure Hierarchy

```
Primary LLM (Groq Llama 3.3)
    ↓ Failure
Fallback LLM (Groq Llama 3.1)
    ↓ Failure
Deterministic-Only Mode
    (No LLM, 100% rule-based)
```

### 19.2.2 Implementation

```python
class LLMAnalyzer:
    def analyze(self, transcript, deterministic_metrics):
        # Try primary model
        for attempt in range(self.max_retries):
            try:
                response = self._call_llm(prompt, self.model)
                if response:
                    return self._parse_response(response)
            except Exception as e:
                logger.warning(f"Primary LLM failed (attempt {attempt+1}): {e}")
        
        # Try fallback model
        if self.groq_fallback_model:
            try:
                response = self._call_llm(prompt, self.groq_fallback_model)
                if response:
                    return self._parse_response(response)
            except Exception as e:
                logger.warning(f"Fallback LLM failed: {e}")
        
        # Return deterministic-only response
        logger.info("All LLM attempts failed. Using deterministic-only mode.")
        return self._get_fallback_response("All LLM attempts failed")
```

### 19.2.3 Graceful Degradation

When LLM fails, system continues with deterministic analysis:

```python
# Fusion engine handles missing LLM
if not llm_results.get("available"):
    # Use deterministic-only weights
    weights = self.fallback_weights  # All deterministic: 1.0, LLM: 0.0
else:
    weights = self.fusion_weights  # Hybrid
```

**Impact on Scores:**
- LLM provides 15-20% improvement in semantic understanding
- Without LLM: Scores based purely on rule-based metrics
- User still receives complete analysis, just without semantic layer

## 19.3 spaCy Model Failures

### 19.3.1 Initialization Check

```python
# app.py startup
try:
    nlp_model = spacy.load("en_core_web_sm")
    print("✓ spaCy model loaded")
except Exception as e:
    print(f"✗ spaCy model failed: {e}")
    print("Run: python -m spacy download en_core_web_sm")
    sys.exit(1)  # Exit if critical model not loaded
```

### 19.3.2 Runtime Error Handling

```python
def analyze_grammar(self, text):
    try:
        doc = self.nlp(text)
        # Analysis logic...
    except Exception as e:
        logger.error(f"spaCy analysis failed: {e}")
        # Return safe fallback
        return {
            "grammar_score": 75,  # Neutral score
            "error_count": 0,
            "real_errors": [],
            "note": "Grammar analysis unavailable"
        }
```

## 19.4 File System Failures

### 19.4.1 Upload Directory Check

```python
# app.py startup
UPLOAD_DIR = Path("uploads")
try:
    UPLOAD_DIR.mkdir(exist_ok=True)
    # Test write permission
    test_file = UPLOAD_DIR / ".test"
    test_file.touch()
    test_file.unlink()
except Exception as e:
    print(f"✗ Cannot create uploads directory: {e}")
    sys.exit(1)
```

### 19.4.2 Cleanup Failures

```python
# Always attempt cleanup, never crash
finally:
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        logger.warning(f"Failed to delete {file_path}: {e}")
        # Continue anyway - cleanup failure is non-critical
```

## 19.5 Memory Limitations

### 19.5.1 Detection

```python
import psutil

def check_memory():
    """Check if sufficient memory available"""
    available_gb = psutil.virtual_memory().available / (1024**3)
    
    if available_gb < 2:
        return False, f"Low memory: {available_gb:.1f}GB available"
    return True, "OK"

# Before loading large model
ok, message = check_memory()
if not ok:
    raise RuntimeError(f"Insufficient memory: {message}")
```

### 19.5.2 Mitigation

- Use smaller Whisper models (`tiny` or `base`)
- Disable LLM analysis
- Limit concurrent requests
- Implement request queuing

---

# 20. Security Considerations

## 20.1 File Upload Security

### 20.1.1 File Size Limits

```python
# config.py
MAX_FILE_SIZE_MB = 50

# app.py
if file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
    raise HTTPException(413, "File too large")
```

### 20.1.2 File Type Validation

```python
ALLOWED_EXTENSIONS = {".wav", ".mp3", ".m4a", ".ogg", ".webm"}

def validate_audio_file(filename):
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(415, "Unsupported format")
```

### 20.1.3 Filename Sanitization

```python
from werkzeug.utils import secure_filename
import time

# Generate safe filename
safe_name = secure_filename(file.filename)
unique_name = f"{int(time.time())}_{safe_name}"
file_path = UPLOAD_DIR / unique_name
```

### 20.1.4 Path Traversal Prevention

```python
# Ensure file stays in uploads directory
file_path = (UPLOAD_DIR / unique_name).resolve()
if not str(file_path).startswith(str(UPLOAD_DIR.resolve())):
    raise HTTPException(400, "Invalid file path")
```

## 20.2 API Security

### 20.2.1 CORS Configuration

**Development (permissive):**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # All origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Production (restricted):**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],  # Only needed methods
    allow_headers=["Content-Type", "Authorization"],
)
```

### 20.2.2 Rate Limiting (Future Enhancement)

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(429, _rate_limit_exceeded_handler)

@app.post("/analyze-speech")
@limiter.limit("10/minute")  # 10 requests per minute
async def analyze_speech(request: Request, file: UploadFile):
    # ...
```

### 20.2.3 API Key Authentication (Future)

```python
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key not in valid_api_keys:
        raise HTTPException(403, "Invalid API key")
    return api_key

@app.post("/analyze-speech")
async def analyze_speech(
    file: UploadFile,
    api_key: str = Depends(verify_api_key)
):
    # ...
```

## 20.3 Data Privacy

### 20.3.1 No Data Retention

- Audio files deleted immediately after processing
- Transcripts not stored in database
- Analysis results returned once, not saved
- No user tracking or analytics

### 20.3.2 LLM API Privacy

**Data Sent to LLM:**
- Transcript text only
- No personally identifiable information
- No audio files sent to LLM

**LLM Provider Policies:**
- Groq: No data retention on API calls
- OpenAI: Can opt-out of data training
- Anthropic: No training on API data

### 20.3.3 Logging Best Practices

```python
# DON'T log sensitive data
logger.info(f"Processing file: {filename}")  # ✓ OK
logger.info(f"Transcript: {transcript}")     # ✗ BAD (PII risk)

# Log metadata only
logger.info(f"Analysis complete: {word_count} words, {duration}s")
```

## 20.4 Dependency Security

### 20.4.1 Regular Updates

```bash
# Check for security vulnerabilities
pip install safety
safety check

# Update dependencies
pip list --outdated
pip install --upgrade <package>
```

### 20.4.2 Pinned Versions

`requirements.txt` uses explicit versions to prevent breaking changes:
```
fastapi==0.104.1     # Exact version
torch==2.1.0         # Locked
whisper>=20231117    # Minimum version
```

## 20.5 Environment Variable Protection

### 20.5.1 .env File Security

```bash
# .gitignore
.env
.env.local
.env.*.local
*.key
secrets/
```

### 20.5.2 API Key Validation

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if LLM_ENABLED and not GROQ_API_KEY:
    print("WARNING: LLM enabled but no API key found")
    print("Set GROQ_API_KEY in .env file")
```

---

# 21. Performance Optimization Strategy

## 21.1 Model Loading Optimization

### 21.1.1 Lazy Loading (Future Enhancement)

```python
class LazyModel:
    def __init__(self, model_loader):
        self._model = None
        self._loader = model_loader
    
    @property
    def model(self):
        if self._model is None:
            self._model = self._loader()
        return self._model

# Usage
transcriber = LazyModel(lambda: whisper.load_model("base"))
```

### 21.1.2 Model Caching

Whisper and spaCy models are loaded once at startup and reused:

```python
# app.py - Global initialization
transcriber = WhisperTranscriber(model_size="base")  # Load once
nlp_model = spacy.load("en_core_web_sm")             # Load once

# Reused for all requests
@app.post("/analyze-speech")
async def analyze_speech(...):
    result = transcriber.transcribe(...)  # Uses cached model
```

## 21.2 Processing Optimization

### 21.2.1 Parallel Independent Operations

```python
# Sequential (slow)
grammar = analyze_grammar(text)
fluency = analyze_fluency(text)
vocabulary = analyze_vocabulary(text)

# Parallel (faster - future enhancement)
import asyncio

async def analyze_all(text):
    tasks = [
        asyncio.to_thread(analyze_grammar, text),
        asyncio.to_thread(analyze_fluency, text),
        asyncio.to_thread(analyze_vocabulary, text)
    ]
    results = await asyncio.gather(*tasks)
    return results
```

### 21.2.2 Early Returns

```python
def analyze_vocabulary(text, nlp):
    # Zero-protection: Return early if no content
    if not text or not text.strip():
        return _return_safe_empty()
    
    doc = nlp(text)
    content_words = [t for t in doc if t.is_alpha and not t.is_stop]
    
    if not content_words:
        return _return_safe_empty()  # Avoid further processing
    
    # Continue with analysis...
```

## 21.3 Memory Optimization

### 21.3.1 Aggressive Cleanup

```python
@app.post("/analyze-speech")
async def analyze_speech(...):
    try:
        # Processing...
        result = analyze(...)
        return result
    finally:
        # Always cleanup
        if 'file_path' in locals():
            try:
                os.remove(file_path)
            except:
                pass
        
        # Force garbage collection for large objects
        import gc
        gc.collect()
```

### 21.3.2 Streaming Responses (Future)

For very long transcripts:

```python
from fastapi.responses import StreamingResponse

async def generate_analysis():
    yield '{"partial_result": '
    yield json.dumps(analyze_partial())
    yield ', "final_result": '
    yield json.dumps(analyze_full())
    yield '}'

@app.post("/analyze-speech")
async def analyze_speech(...):
    return StreamingResponse(generate_analysis(), media_type="application/json")
```

## 21.4 LLM Optimization

### 21.4.1 Prompt Optimization

**Bad (verbose):**
```python
prompt = f"""
You are an expert speech analyst. Please carefully analyze the following
transcript and provide detailed feedback on grammar, vocabulary, and clarity.

Transcript: {transcript}

Please structure your response as JSON with the following fields: ...
"""
```

**Good (concise):**
```python
prompt = f"""Analyze speech (JSON only):

Transcript: {transcript}

Return:
{{"grammar": 0-100, "clarity": 0-100, ...}}"""
```

Shorter prompts → Faster LLM response → Lower cost

### 21.4.2 Token Limit Configuration

```python
# config.py
LLM_MAX_TOKENS = 800  # Sufficient for structured output

# Prevents overly long LLM responses
```

### 21.4.3 Temperature for Speed

```python
LLM_TEMPERATURE = 0.3  # Lower = more deterministic = faster
```

## 21.5 Caching Strategy (Future)

### 21.5.1 Transcript Hash Caching

```python
import hashlib
import redis

r = redis.Redis(host='localhost', port=6379, db=0)

def cache_key(transcript):
    return hashlib.sha256(transcript.encode()).hexdigest()

def analyze_with_cache(transcript):
    key = cache_key(transcript)
    
    # Check cache
    cached = r.get(key)
    if cached:
        return json.loads(cached)
    
    # Analyze
    result = analyze(transcript)
    
    # Store in cache (1 hour TTL)
    r.setex(key, 3600, json.dumps(result))
    
    return result
```

## 21.6 Database Query Optimization (If Implemented)

### 21.6.1 Indexes

```sql
-- Frequently queried fields
CREATE INDEX idx_analyses_user_created ON analyses(user_id, created_at DESC);
CREATE INDEX idx_analyses_score ON analyses(overall_score);

-- Composite indexes for common queries
CREATE INDEX idx_analyses_user_type_date 
ON analyses(user_id, speech_type, created_at DESC);
```

### 21.6.2 Query Optimization

```python
# Bad: N+1 query problem
analyses = db.query(Analysis).filter(user_id=uid).all()
for a in analyses:
    user = db.query(User).get(a.user_id)  # N queries!

# Good: Eager loading
analyses = db.query(Analysis)\
    .options(joinedload(Analysis.user))\
    .filter(user_id=uid)\
    .all()
```

## 21.7 Frontend Optimization

### 21.7.1 Compression

```python
# app.py
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

### 21.7.2 Static File Caching

```html
<!-- index.html -->
<link rel="stylesheet" href="/static/styles.css?v=3.4">
<script src="/static/app.js?v=3.4"></script>
```

### 21.7.3 Audio Compression Before Upload

```javascript
// app.js
async function compressAudio(blob) {
    // Convert to lower bitrate MP3 if large
    if (blob.size > 10 * 1024 * 1024) {  // > 10MB
        // Use Web Audio API or library to reduce bitrate
        return await reduceQuality(blob, targetBitrate=128);
    }
    return blob;
}
```

---

# 22. Future Enhancements

## 22.1 Planned Features (Priority Order)

### 22.1.1 Real-Time Audio Analysis

**Description:** Live transcription and analysis during recording

**Technical Requirements:**
- WebSocket connection for streaming
- Incremental Whisper transcription
- Partial analysis updates every 5 seconds

**Implementation Sketch:**
```python
from fastapi import WebSocket

@app.websocket("/ws/analyze")
async def websocket_analyze(websocket: WebSocket):
    await websocket.accept()
    
    audio_buffer = []
    
    while True:
        # Receive audio chunks
        chunk = await websocket.receive_bytes()
        audio_buffer.append(chunk)
        
        # Transcribe accumulated audio
        if len(audio_buffer) >= chunk_threshold:
            partial_transcript = transcribe_partial(audio_buffer)
            partial_analysis = analyze_partial(partial_transcript)
            
            await websocket.send_json(partial_analysis)
```

### 22.1.2 Multi-Language Support

**Target Languages:**
- Spanish, French, German, Chinese, Japanese

**Changes Required:**
1. Language detection in Whisper
2. Language-specific spaCy models
3. Language-specific grammar rules
4. Translated UI

**Configuration:**
```python
SUPPORTED_LANGUAGES = ["en", "es", "fr", "de", "zh", "ja"]

SPACY_MODELS = {
    "en": "en_core_web_sm",
    "es": "es_core_news_sm",
    "fr": "fr_core_news_sm",
    # ...
}

def load_language_model(lang_code):
    return spacy.load(SPACY_MODELS[lang_code])
```

### 22.1.3 Speaker Diarization

**Description:** Identify and analyze multiple speakers separately

**Technical Approach:**
- Use pyannote.audio for speaker separation
- Segment transcript by speaker
- Provide per-speaker analysis

**Output Format:**
```json
{
  "speakers": [
    {
      "speaker_id": "SPEAKER_1",
      "duration": 65.3,
      "word_count": 180,
      "analysis": { /* individual scores */ }
    },
    {
      "speaker_id": "SPEAKER_2",
      "duration": 55.2,
      "word_count": 150,
      "analysis": { /* individual scores */ }
    }
  ],
  "overall": { /* combined analysis */ }
}
```

### 22.1.4 Emotion Detection

**Description:** Detect emotional tone (confident, nervous, enthusiastic)

**Technical Approach:**
- Audio prosody analysis (librosa)
- Sentiment analysis on transcript
- Combine acoustic and linguistic features

**Metrics:**
- Speech rate variability (nervousness)
- Pitch variation (enthusiasm)
- Linguistic sentiment (positive/negative)

### 22.1.5 Video Analysis (Slides + Speech)

**Description:** Analyze presentation with slides

**Components:**
1. Extract slides from video (OpenCV)
2. OCR text from slides (Tesseract)
3. Analyze slide-speech alignment
4. Detect slide transitions

**Metrics:**
- Slide-speech coherence
- Slide complexity (text density)
- Transition smoothness

### 22.1.6 Progress Tracking Dashboard

**Description:** Track improvement over time

**Database Schema:**
```sql
CREATE TABLE user_progress (
    user_id UUID,
    date DATE,
    avg_overall_score FLOAT,
    avg_grammar_score FLOAT,
    speech_count INTEGER,
    improvement_rate FLOAT,  -- % change from previous period
    
    PRIMARY KEY (user_id, date)
);
```

**Visualization:**
- Line chart: Score over time
- Radar chart: Domain scores comparison
- Bar chart: Category improvements

### 22.1.7 AI Coach Mode

**Description:** Interactive improvement suggestions

**Features:**
- Practice exercises based on weaknesses
- Targeted vocabulary drills
- Grammar correction games
- Fluency training (pacing metronome)

**Example:**
```python
def generate_practice_exercises(analysis):
    exercises = []
    
    if analysis["grammar_score"] < 70:
        # Generate verb form exercises
        exercises.append({
            "type": "verb_conjugation",
            "difficulty": "medium",
            "exercises": generate_verb_drills(errors=analysis["grammar_errors"])
        })
    
    if analysis["vocabulary_score"] < 70:
        # Suggest advanced word alternatives
        exercises.append({
            "type": "vocabulary_expansion",
            "word_pairs": suggest_upgrades(analysis["common_words"])
        })
    
    return exercises
```

### 22.1.8 API Rate Limiting & Quotas

**Implementation:**
```python
from fastapi_limiter import FastAPILimiter
from fastapi_limiter.depends import RateLimiter

@app.post("/analyze-speech")
@limiter.limit("10/minute", per_method=True)
async def analyze_speech(...):
    # Free tier: 10 requests/minute
    pass

# Premium tier check
def check_quota(user_id):
    usage = get_monthly_usage(user_id)
    tier = get_user_tier(user_id)
    
    limits = {
        "free": 20,
        "pro": 500,
        "enterprise": 999999
    }
    
    if usage >= limits[tier]:
        raise HTTPException(429, "Quota exceeded")
```

### 22.1.9 Custom Domain Weights

**Description:** Let users adjust scoring weights

**UI:**
```html
<input type="range" min="0" max="100" value="30" id="grammar-weight">
<label>Grammar: <span>30%</span></label>
```

**Backend:**
```python
@app.post("/analyze-speech")
async def analyze_speech(
    file: UploadFile,
    custom_weights: Optional[Dict[str, float]] = None
):
    if custom_weights:
        # Validate weights sum to 100%
        if abs(sum(custom_weights.values()) - 1.0) > 0.01:
            raise HTTPException(400, "Weights must sum to 100%")
        
        # Use custom weights
        scoring_system.set_weights(custom_weights)
    
    result = analyze(file)
    return result
```

### 22.1.10 Export & Reporting

**Formats:**
- PDF report with charts
- CSV export for data analysis
- PowerPoint presentation

**Implementation:**
```python
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def generate_pdf_report(analysis, filename):
    pdf = canvas.Canvas(filename, pagesize=A4)
    
    # Title
    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(100, 800, "Speech Analysis Report")
    
    # Overall score
    pdf.setFont("Helvetica", 14)
    pdf.drawString(100, 750, f"Overall Score: {analysis['score']['overall']}/100")
    
    # Breakdown
    y = 700
    for domain, metrics in analysis['analysis'].items():
        pdf.drawString(100, y, f"{domain.title()}: {metrics['score']}/100")
        y -= 30
    
    # Improvement suggestions
    y = 500
    pdf.drawString(100, y, "Improvement Suggestions:")
    y -= 30
    for suggestion in analysis['improvement_plan']['suggestions']:
        pdf.drawString(110, y, f"• {suggestion['suggestion']}")
        y -= 20
    
    pdf.save()
```

## 22.2 Research & Experimental Features

### 22.2.1 Pronunciation Analysis

Using phonetic transcription:
```python
from phonemizer import phonemize

def analyze_pronunciation(audio_path, transcript):
    # Expected pronunciation
    expected_phonemes = phonemize(transcript, language='en-us')
    
    # Actual pronunciation (from Whisper + phoneme model)
    actual_phonemes = extract_phonemes(audio_path)
    
    # Compare
    errors = compare_phonemes(expected, actual)
    
    return {
        "pronunciation_score": calculate_score(errors),
        "mispronunciations": errors
    }
```

### 22.2.2 Gesture Analysis (Video)

Using pose estimation:
```python
import mediapipe as mp

def analyze_gestures(video_path):
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose()
    
    # Detect hand movements, posture
    gestures = []
    
    video = cv2.VideoCapture(video_path)
    while video.isOpened():
        ret, frame = video.read()
        if not ret:
            break
        
        results = pose.process(frame)
        if results.pose_landmarks:
            gestures.append(analyze_pose(results.pose_landmarks))
    
    return {
        "hand_gestures": count_hand_movements(gestures),
        "posture_score": evaluate_posture(gestures),
        "engagement_score": measure_dynamism(gestures)
    }
```

### 22.2.3 Audience Engagement Prediction

ML model trained on engagement data:
```python
from sklearn.ensemble import RandomForestRegressor

def predict_engagement(analysis):
    features = [
        analysis["clarity_score"],
        analysis["confidence_score"],
        analysis["rhetorical_device_count"],
        analysis["wpm"],
        analysis["lexical_diversity"]
    ]
    
    model = load_engagement_model()
    engagement_score = model.predict([features])[0]
    
    return engagement_score  # 0-100
```

---

# 23. Versioning Strategy

## 23.1 Semantic Versioning

**Format:** MAJOR.MINOR.PATCH

- **MAJOR** (v1, v2, v3): Breaking API changes
- **MINOR** (v3.1, v3.2, v3.3): New features, backward compatible
- **PATCH** (v3.3.1, v3.3.2): Bug fixes

**Current Version:** v3.4

## 23.2 Version History

| Version | Date | Changes |
|---------|------|---------|
| v3.4 | March 2026 | Current production version |
| v3.3 | Feb 2026 | Vocabulary capping mechanism |
| v3.2 | Jan 2026 | Improved LLM prompt templates |
| v3.1 | Dec 2025 | Groq Llama 3.3 integration |
| v3.0 | Nov 2025 | Hybrid architecture (3-layer) |
| v2.1 | Oct 2025 | Grammar false positive fixes |
| v2.0 | Sep 2025 | spaCy dependency parsing |
| v1.5 | Aug 2025 | Whisper integration |
| v1.0 | Jul 2025 | Initial release |

## 23.3 API Versioning (Future)

When breaking changes are needed:

### 23.3.1 URL Versioning

```python
# app_v1.py
@app.post("/v1/analyze-speech")
async def analyze_speech_v1(...):
    # Old behavior
    pass

# app_v2.py
@app.post("/v2/analyze-speech")
async def analyze_speech_v2(...):
    # New behavior
    pass
```

### 23.3.2 Header Versioning

```python
from fastapi import Header

@app.post("/analyze-speech")
async def analyze_speech(
    api_version: str = Header(default="v1", alias="API-Version")
):
    if api_version == "v1":
        return analyze_v1(...)
    elif api_version == "v2":
        return analyze_v2(...)
    else:
        raise HTTPException(400, f"Unsupported API version: {api_version}")
```

## 23.4 Backward Compatibility

### 23.4.1 Response Format Guarantee

**Commitment:** Response schema for `/analyze-speech` will remain compatible within major version.

**Adding Fields:**
```python
# v3.4 response
{
  "score": {...},
  "analysis": {...},
  "new_field_v34": {...}  # ✓ OK - additive change
}
```

**Removing Fields:**
```python
# v4.0 only (new major version)
{
  "score": {...},
  # "deprecated_field" removed  # Breaking change
}
```

### 23.4.2 Configuration Compatibility

Old configuration files work with new versions:

```python
# config.py
# Support legacy config keys
WHISPER_MODEL = getattr(config, "WHISPER_MODEL_SIZE", "base")
LLM_ENABLED = getattr(config, "ENABLE_LLM", True)
```

## 23.5 Deprecation Policy

### 23.5.1 Deprecation Notice Period

- **Features**: 2 minor versions before removal
- **API endpoints**: 1 major version notice

**Example:**
- v3.4: Feature X announced as deprecated
- v3.5: Feature X still works, warning logged
- v3.6: Feature X still works, warning in docs
- v4.0: Feature X removed

### 23.5.2 Deprecation Warnings

```python
import warnings

@app.post("/legacy-analyze")
async def legacy_analyze(...):
    warnings.warn(
        "This endpoint is deprecated and will be removed in v4.0. "
        "Use /analyze-speech instead.",
        DeprecationWarning
    )
    
    # Old implementation
    return old_analyze(...)
```

## 23.6 Model Version Tracking

### 23.6.1 Store Model Versions in Response

```json
{
  "score": {...},
  "analysis": {...},
  "_metadata": {
    "system_version": "3.4",
    "whisper_version": "20231117",
    "spacy_version": "3.7.2",
    "llm_model": "llama-3.3-70b-versatile",
    "analysis_timestamp": "2026-03-02T10:30:00Z"
  }
}
```

### 23.6.2 Model Migration

When upgrading spaCy or Whisper:

```python
# Version check
import spacy
required_version = "3.7.0"
installed_version = spacy.__version__

if version.parse(installed_version) < version.parse(required_version):
    raise RuntimeError(
        f"spaCy {required_version}+ required, found {installed_version}"
    )
```

---

# 24. Full Rebuild Checklist

## 24.1 Environment Setup

- [ ] Python 3.8+ installed
- [ ] pip installed and updated (`python -m pip install --upgrade pip`)
- [ ] Git installed (for version control)
- [ ] 4GB+ RAM available
- [ ] 2GB free disk space

## 24.2 Project Structure Creation

```bash
mkdir AI-Service
cd AI-Service

# Create directories
mkdir modules
mkdir static
mkdir uploads
mkdir tests

# Create files
touch app.py
touch config.py
touch requirements.txt
touch setup.ps1
touch .env
touch .gitignore
touch README.md
```

## 24.3 Dependencies Installation

**Step 1:** Create `requirements.txt`:
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
python-multipart==0.0.6
openai-whisper==20231117
torch==2.1.0
torchaudio==2.1.0
spacy==3.7.2
wordfreq==3.1.1
openai>=1.0.0
anthropic>=0.7.0
groq>=0.4.0
pydub==0.25.1
soundfile==0.12.1
librosa==0.10.1
numpy==1.26.2
python-dotenv==1.0.0
```

**Step 2:** Install:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## 24.4 Configuration File (`config.py`)

```python
"""Configuration File"""

# Model Settings
WHISPER_MODEL_SIZE = "base"
SPACY_MODEL = "en_core_web_sm"

# Server Settings
HOST = "0.0.0.0"
PORT = 8000
RELOAD = False

# Analysis Thresholds
MAX_AUDIO_DURATION = 300
MAX_FILE_SIZE_MB = 50
ALLOWED_AUDIO_FORMATS = [".wav", ".mp3", ".m4a", ".ogg", ".webm"]

# Scoring Weights
DOMAIN_WEIGHTS = {
    "grammar": 0.30,
    "fluency": 0.20,
    "vocabulary": 0.20,
    "clarity": 0.15,
    "confidence": 0.15
}

# LLM Settings
import os
from dotenv import load_dotenv
load_dotenv()

LLM_ENABLED = True
LLM_PROVIDER = "groq"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODELS = {
    "groq": "llama-3.3-70b-versatile"
}
LLM_TIMEOUT = 30
LLM_MAX_RETRIES = 3
LLM_TEMPERATURE = 0.3
LLM_MAX_TOKENS = 800

# Fusion Weights
FUSION_WEIGHTS = {
    "grammar": {"deterministic": 0.65, "llm": 0.35},
    "vocabulary": {"deterministic": 0.75, "llm": 0.25},
    "fluency": {"deterministic": 0.80, "llm": 0.20},
    "clarity": {"deterministic": 0.40, "llm": 0.60},
    "confidence": {"deterministic": 1.0, "llm": 0.0}
}

# Grade Thresholds
GRADE_THRESHOLDS = {
    "A": 90,
    "B": 80,
    "C": 70,
    "D": 60,
    "E": 0
}
```

## 24.5 Core Modules Implementation

### 24.5.1 Transcription Module (`modules/transcription.py`)

```python
"""Whisper Transcription Module"""
import whisper

class WhisperTranscriber:
    def __init__(self, model_size="base"):
        print(f"Loading Whisper model: {model_size}...")
        self.model = whisper.load_model(model_size)
        print("✓ Whisper model loaded")
    
    def transcribe(self, audio_path):
        result = self.model.transcribe(audio_path, word_timestamps=True, verbose=False)
        
        transcript = result["text"].strip()
        duration = result.get("segments", [{}])[-1].get("end", 0)
        word_count = len(transcript.split())
        
        return {
            "transcript": transcript,
            "duration": round(duration, 2),
            "word_count": word_count,
            "language": result.get("language", "en")
        }
```

### 24.5.2 Grammar Module (`modules/grammar.py`)

See section 12.3 for complete implementation

### 24.5.3 Fluency Module (`modules/fluency.py`)

See section 13.1 for complete implementation

### 24.5.4 Vocabulary Module (`modules/vocabulary_analysis.py`)

See section 13.2 for complete implementation

### 24.5.5 Other Modules

**Required modules** (copy from existing code):
- `preprocessing.py`: Text normalization
- `rhetoric.py`: Rhetorical device detection
- `ml_classifier.py`: Speech type classification
- `llm_analysis.py`: LLM integration
- `fusion_engine.py`: Score fusion
- `report_generator.py`: Report generation
- `scoring.py`: Hybrid scoring orchestrator

## 24.6 Main Application (`app.py`)

```python
"""AI Speech Evaluation System - Main Application"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os
from pathlib import Path

from modules.transcription import WhisperTranscriber
from modules.preprocessing import TranscriptPreprocessor
from modules.grammar import SmartGrammarDetector
from modules.fluency import FluencyAnalyzer
from modules.vocabulary_analysis import analyze_vocabulary, calculate_vocabulary_score
from modules.rhetoric import RhetoricalDeviceDetector
from modules.ml_classifier import SpeechTypeClassifier
from modules.scoring import HybridScoringSystem
import spacy

app = FastAPI(title="Speech Evaluation API", version="3.4")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

transcriber = WhisperTranscriber(model_size="base")
preprocessor = TranscriptPreprocessor()
nlp_model = spacy.load("en_core_web_sm")
grammar_detector = SmartGrammarDetector(nlp=nlp_model)
fluency_analyzer = FluencyAnalyzer(nlp=nlp_model)
rhetoric_detector = RhetoricalDeviceDetector()
speech_classifier = SpeechTypeClassifier()
scoring_system = HybridScoringSystem()

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    return {"message": "Speech Evaluation API"}

@app.post("/analyze-speech")
async def analyze_speech(file: UploadFile = File(...)):
    # Implementation from section 9.2
    pass

@app.post("/analyze-text")
async def analyze_text(input_data: TextInput):
    # Implementation from section 9.2
    pass

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "version": "3.4",
        "whisper_loaded": transcriber.model is not None,
        "spacy_loaded": True
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
```

## 24.7 Frontend Files

### 24.7.1 HTML (`static/index.html`)

See section 10.2 for complete HTML structure

### 24.7.2 JavaScript (`static/app.js`)

See section 10.3 for complete JavaScript implementation

## 24.8 Environment Configuration

Create `.env`:
```env
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
```

Create `.gitignore`:
```
venv/
__pycache__/
*.pyc
.env
.env.local
uploads/*
!uploads/.gitkeep
*.log
.DS_Store
```

## 24.9 Testing

Create `tests/test_basic.py`:
```python
import requests

def test_health():
    response = requests.get("http://localhost:8000/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_analyze_text():
    payload = {
        "text": "Today I want to discuss innovation in technology.",
        "duration": 10.0
    }
    response = requests.post("http://localhost:8000/analyze-text", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "score" in data
    assert "overall" in data["score"]
```

Run tests:
```bash
pytest tests/
```

## 24.10 Deployment Preparation

**Step 1:** Create `setup.ps1` (Windows setup script)

**Step 2:** Create documentation:
- README.md
- DOCUMENTATION.md (this document)
- API_REFERENCE.md

**Step 3:** Version control:
```bash
git init
git add .
git commit -m "Initial commit: AI Speech Evaluation System v3.4"
```

## 24.11 Validation Checklist

- [ ] All dependencies install without errors
- [ ] Whisper model loads successfully
- [ ] spaCy model loads successfully
- [ ] Server starts on port 8000
- [ ] Frontend loads in browser
- [ ] `/health` endpoint returns 200
- [ ] Text analysis works
- [ ] Audio upload analysis works
- [ ] LLM integration works (if enabled)
- [ ] Error handling works (invalid file, timeout, etc.)
- [ ] File cleanup works (uploads directory remains empty)

## 24.12 Production Readiness

- [ ] Security: CORS configured for production domain
- [ ] Security: File upload validation working
- [ ] Security: API keys in environment variables
- [ ] Performance: Model loading time acceptable
- [ ] Performance: Analysis completes in < 30 seconds
- [ ] Monitoring: Logging configured
- [ ] Monitoring: Error tracking enabled
- [ ] Documentation: All endpoints documented
- [ ] Documentation: Setup guide complete
- [ ] Backup: Code in version control
- [ ] Deployment: Server configuration validated

---

# END OF DOCUMENT

**Document Status:** Complete  
**Total Sections:** 24  
**Total Pages (estimated):** 180+  
**Reconstruction Grade:** ✓ Production-Ready Blueprint

This document provides complete specifications to rebuild the AI Speech Evaluation System from scratch. All critical implementation details, formulas, configurations, and architectural decisions are documented for full system reconstruction.

**Next Steps:**
1. Use this document as reference during development
2. Update version numbers when making changes
3. Keep section 23 (Version History) updated
4. Review and update annually or with major changes

---

**Document End**
