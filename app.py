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

from modules.transcription import WhisperTranscriber
from modules.preprocessing import TranscriptPreprocessor
from modules.grammar import SmartGrammarDetector
from modules.rhetoric import RhetoricalDeviceDetector
from modules.fluency import FluencyAnalyzer
from modules.vocabulary_analysis import analyze_vocabulary, calculate_vocabulary_score
from modules.scoring import HybridScoringSystem
from modules.ml_classifier import SpeechTypeClassifier
import spacy

app = FastAPI(title="Speech Evaluation API", version="2.0.0")

# Pydantic model for text input
class TextInput(BaseModel):
    text: str
    duration: Optional[float] = None  # Optional: estimated speaking duration in seconds

# CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create necessary directories
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Initialize modules
transcriber = WhisperTranscriber(model_size="base")
preprocessor = TranscriptPreprocessor()

# Load shared spaCy model (used by multiple modules)
print("Loading spaCy model...")
nlp_model = spacy.load("en_core_web_sm")
print("OK - spaCy model loaded")

grammar_detector = SmartGrammarDetector(nlp=nlp_model)
rhetoric_detector = RhetoricalDeviceDetector()
fluency_analyzer = FluencyAnalyzer(nlp=nlp_model)
scoring_system = HybridScoringSystem()
speech_classifier = SpeechTypeClassifier()

# Serve static files (frontend)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

def transform_report_for_frontend(report: dict, cleaned_transcript: str, 
                                   grammar_analysis: dict, fluency_analysis: dict,
                                   vocabulary_analysis: dict, rhetoric_analysis: dict,
                                   word_count: int, duration: float, 
                                   quality_metrics: dict, speech_type: str) -> dict:
    """
    Transform new hybrid architecture report to legacy frontend format
    Properly calculates contributions using CALIBRATED weights
    """
    # Get contributions from report (calculated by report_generator)
    contributions = report.get("contributions", {})
    
    # Fallback: calculate if not present (using DOMAIN_WEIGHTS)
    if not contributions:
        from config import DOMAIN_WEIGHTS
        contributions = {}
        for domain, weight in DOMAIN_WEIGHTS.items():
            score = report["scores"].get(domain, 0)
            contributions[domain] = round(score * weight, 1)
    
    return {
        "score": {
            "overall": report["overall_score"],
            "grade": report["grade"],
            "rhetorical_bonus": 0,  # Set if applicable
            "breakdown": {
                "grammar": {
                    "score": report["scores"]["grammar"],
                    "contribution": contributions.get("grammar", 0)
                },
                "fluency": {
                    "score": fluency_analysis["fluency_score"],
                    "contribution": contributions.get("fluency", 0)
                },
                "vocabulary": {
                    "score": report["scores"]["vocabulary"],
                    "contribution": contributions.get("vocabulary", 0)
                },
                "clarity": {
                    "score": report["scores"]["clarity"],
                    "contribution": contributions.get("clarity", 0)
                },
                "confidence": {
                    "score": report["scores"]["confidence"],
                    "contribution": contributions.get("confidence", 0)
                }
            }
        },
        "metadata": {
            "speech_type": speech_type,
            "duration": duration,
            "word_count": word_count,
            "transcription_quality": quality_metrics.get("quality_level", "good"),
            "is_rhetorical": rhetoric_analysis.get("device_count", 0) > 3
        },
        "transcript": cleaned_transcript,
        "analysis": {
            "grammar": {
                "score": grammar_analysis["grammar_score"],
                "error_count": grammar_analysis["error_count"],
                "error_rate": grammar_analysis.get("error_rate", 0),
                "real_errors": grammar_analysis["real_grammar_errors"],
                "minor_errors": grammar_analysis.get("minor_errors", 0),
                "verb_construction_errors": grammar_analysis.get("verb_construction_errors", 0),
                "structural_errors": grammar_analysis.get("structural_errors", 0)
            },
            "fluency": {
                "score": fluency_analysis["fluency_score"],
                "wpm": fluency_analysis["wpm"],
                "wpm_assessment": fluency_analysis.get("wpm_assessment", "unknown"),
                "filler_analysis": fluency_analysis["filler_word_analysis"]
            },
            "vocabulary": {
                "score": report["scores"]["vocabulary"],
                "lexical_diversity": vocabulary_analysis["lexical_diversity"],
                "total_content_words": vocabulary_analysis["total_content_words"],
                "unique_content_words": vocabulary_analysis["unique_content_words"],
                "word_distribution": {
                    "common_count": vocabulary_analysis["common_count"],
                    "common_percentage": vocabulary_analysis["common_pct"],
                    "academic_count": vocabulary_analysis["academic_count"],
                    "academic_percentage": vocabulary_analysis["academic_pct"],
                    "advanced_count": vocabulary_analysis["advanced_count"],
                    "advanced_percentage": vocabulary_analysis["advanced_pct"]
                },
                "sophisticated_words": vocabulary_analysis["sophisticated_sample"]
            },
            "rhetoric": {
                "devices_detected": rhetoric_analysis["rhetorical_devices"],
                "device_count": rhetoric_analysis["device_count"],
                "persuasive_score": report["deterministic_analysis"]["rhetorical_score"]
            }
        },
        "persuasive_message": report.get("persuasive_message", "Persuasive techniques evaluated."),
        "overall_message": report.get("overall_assessment", "Your speech has been evaluated."),
        "improvement_plan": report["improvement_plan"],
        "_hybrid_report": report  # Keep full report for debugging
    }

@app.get("/")
async def root():
    """Serve the frontend HTML"""
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    return {"message": "Speech Evaluation API is running. Upload audio to /analyze-speech"}

@app.post("/analyze-text")
async def analyze_text(input_data: TextInput):
    """
    Endpoint for analyzing pasted text directly (no audio upload)
    Accepts transcript text and optional duration
    """
    try:
        raw_transcript = input_data.text.strip()
        
        if not raw_transcript:
            raise HTTPException(status_code=400, detail="No text provided")
        
        # Estimate duration if not provided (approximate WPM: 150)
        word_count = len(raw_transcript.split())
        duration_seconds = input_data.duration if input_data.duration else (word_count / 150) * 60
        
        # Step 1: Preprocess transcript
        print("Preprocessing transcript...")
        cleaned_transcript = preprocessor.preprocess(raw_transcript)
        quality_metrics = preprocessor.detect_transcription_quality(cleaned_transcript)
        
        # Step 2: Classify speech type
        print("Classifying speech type...")
        speech_type = speech_classifier.classify(cleaned_transcript)
        
        # Step 3: Detect rhetorical devices
        print("Detecting rhetorical devices...")
        rhetoric_analysis = rhetoric_detector.detect_devices(cleaned_transcript)
        
        # Step 4: Smart grammar detection
        print("Analyzing grammar...")
        grammar_analysis = grammar_detector.analyze_grammar(
            cleaned_transcript,
            rhetorical_context=rhetoric_analysis
        )
        
        # Step 5: Fluency analysis
        print("Analyzing fluency...")
        fluency_analysis = fluency_analyzer.analyze_fluency(
            cleaned_transcript,
            speech_type=speech_type,
            duration_seconds=duration_seconds,
            grammar_error_rate=grammar_analysis.get("error_rate", 0)
        )
        
        # Step 6: Vocabulary analysis (NEW MODULE)
        print("Analyzing vocabulary...")
        vocabulary_analysis = analyze_vocabulary(cleaned_transcript, nlp_model)
        vocabulary_score = calculate_vocabulary_score(vocabulary_analysis)
        
        # Step 7: Hybrid Scoring (3-Layer Architecture)
        print("Running hybrid analysis (Deterministic + LLM + Fusion)...")
        
        # Prepare results for hybrid system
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
        
        # Run hybrid analysis
        report = scoring_system.analyze_speech(
            transcript=cleaned_transcript,
            grammar_results=grammar_results,
            vocabulary_results=vocabulary_results,
            fluency_results=fluency_results,
            rhetoric_results=rhetoric_analysis,
            speech_type=speech_type,
            metadata=metadata
        )
        
        # Add original analysis details for backwards compatibility
        report["raw_analysis"] = {
            "grammar": {
                "score": grammar_analysis["grammar_score"],
                "real_errors": grammar_analysis["real_grammar_errors"],
                "error_count": grammar_analysis["error_count"],
                "minor_errors": grammar_analysis.get("minor_errors", 0),
                "verb_construction_errors": grammar_analysis.get("verb_construction_errors", 0),
                "structural_errors": grammar_analysis.get("structural_errors", 0)
            },
            "fluency": {
                "score": fluency_analysis["fluency_score"],
                "wpm": fluency_analysis["wpm"],
                "wpm_assessment": fluency_analysis.get("wpm_assessment", "unknown"),
                "filler_analysis": fluency_analysis["filler_word_analysis"]
            },
            "vocabulary": {
                "score": vocabulary_score,
                "lexical_diversity": vocabulary_analysis["lexical_diversity"],
                "total_content_words": vocabulary_analysis["total_content_words"],
                "unique_content_words": vocabulary_analysis["unique_content_words"],
                "word_distribution": {
                    "common_count": vocabulary_analysis["common_count"],
                    "common_percentage": vocabulary_analysis["common_pct"],
                    "academic_count": vocabulary_analysis["academic_count"],
                    "academic_percentage": vocabulary_analysis["academic_pct"],
                    "advanced_count": vocabulary_analysis["advanced_count"],
                    "advanced_percentage": vocabulary_analysis["advanced_pct"]
                },
                "sophisticated_words": vocabulary_analysis["sophisticated_sample"]
            },
            "rhetoric": {
                "devices_detected": rhetoric_analysis["rhetorical_devices"],
                "device_count": rhetoric_analysis["device_count"],
                "persuasive_score": rhetoric_analysis["persuasive_score"]
            }
        }
        
        # Transform report to frontend-compatible format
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
    
    except Exception as e:
        # Print full error for debugging
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error processing text: {str(e)}")

@app.post("/analyze-speech")
async def analyze_speech(audio: UploadFile = File(...)):
    """
    Main endpoint for speech analysis
    Accepts audio file, transcribes, analyzes, and returns detailed report
    """
    try:
        # Validate file type
        allowed_extensions = [".wav", ".mp3", ".m4a", ".ogg", ".webm"]
        file_ext = os.path.splitext(audio.filename)[1].lower()
        
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid file type. Allowed: {', '.join(allowed_extensions)}"
            )
        
        # Save uploaded file temporarily
        file_path = UPLOAD_DIR / f"temp_{audio.filename}"
        with open(file_path, "wb") as buffer:
            content = await audio.read()
            buffer.write(content)
        
        # Step 1: Transcribe audio using Whisper
        print(f"Transcribing audio: {audio.filename}")
        transcription_result = transcriber.transcribe(str(file_path))
        
        if not transcription_result["transcript"].strip():
            raise HTTPException(status_code=400, detail="No speech detected in audio")
        
        raw_transcript = transcription_result["transcript"]
        
        # Step 2: Preprocess transcript
        print("Preprocessing transcript...")
        cleaned_transcript = preprocessor.preprocess(raw_transcript)
        quality_metrics = preprocessor.detect_transcription_quality(cleaned_transcript)
        
        # Step 3: Classify speech type
        print("Classifying speech type...")
        speech_type = speech_classifier.classify(cleaned_transcript)
        
        # Step 4: Detect rhetorical devices
        print("Detecting rhetorical devices...")
        rhetoric_analysis = rhetoric_detector.detect_devices(cleaned_transcript)
        
        # Step 5: Smart grammar detection (dependency parsing)
        print("Analyzing grammar with dependency parsing...")
        grammar_analysis = grammar_detector.analyze_grammar(
            cleaned_transcript,
            rhetorical_context=rhetoric_analysis
        )
        
        # Step 6: Fluency analysis (speech-type aware)
        print("Analyzing fluency...")
        fluency_analysis = fluency_analyzer.analyze_fluency(
            cleaned_transcript, 
            speech_type=speech_type,
            duration_seconds=transcription_result["duration"],
            grammar_error_rate=grammar_analysis.get("error_rate", 0)
        )
        
        # Step 7: Vocabulary analysis (frequency-based)
        print("Analyzing vocabulary...")
        vocabulary_analysis = analyze_vocabulary(cleaned_transcript, nlp_model)
        vocabulary_score = calculate_vocabulary_score(vocabulary_analysis)
        
        # Step 8: Hybrid Scoring (3-Layer Architecture)
        print("Running hybrid analysis (Deterministic + LLM + Fusion)...")
        
        # Prepare results for hybrid system
        grammar_results = {
            "grammar_score": grammar_analysis["grammar_score"],
            "structural_errors": grammar_analysis.get("structural_errors", 0),
            "verb_construction_errors": grammar_analysis.get("verb_construction_errors", 0),
            "real_grammar_errors": grammar_analysis.get("real_grammar_errors", []),
            "word_count": transcription_result["word_count"]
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
            "word_count": transcription_result["word_count"]
        }
        
        metadata = {
            "word_count": transcription_result["word_count"],
            "duration_seconds": transcription_result["duration"],
            "speech_type": speech_type,
            "transcription_confidence": quality_metrics.get("overall_quality", 1.0),
            "wpm": fluency_analysis["wpm"]
        }
        
        # Run hybrid analysis
        report = scoring_system.analyze_speech(
            transcript=cleaned_transcript,
            grammar_results=grammar_results,
            vocabulary_results=vocabulary_results,
            fluency_results=fluency_results,
            rhetoric_results=rhetoric_analysis,
            speech_type=speech_type,
            metadata=metadata
        )
        
        # Add original analysis details for backwards compatibility
        report["raw_analysis"] = {
            "grammar": {
                "score": grammar_analysis["grammar_score"],
                "real_errors": grammar_analysis["real_grammar_errors"],
                "error_count": grammar_analysis["error_count"],
                "minor_errors": grammar_analysis.get("minor_errors", 0),
                "verb_construction_errors": grammar_analysis.get("verb_construction_errors", 0),
                "structural_errors": grammar_analysis.get("structural_errors", 0)
            },
            "fluency": {
                "score": fluency_analysis["fluency_score"],
                "wpm": fluency_analysis["wpm"],
                "wpm_assessment": fluency_analysis.get("wpm_assessment", "unknown"),
                "filler_analysis": fluency_analysis["filler_word_analysis"]
            },
            "vocabulary": {
                "score": vocabulary_score,
                "lexical_diversity": vocabulary_analysis["lexical_diversity"],
                "total_content_words": vocabulary_analysis["total_content_words"],
                "unique_content_words": vocabulary_analysis["unique_content_words"],
                "word_distribution": {
                    "common_count": vocabulary_analysis["common_count"],
                    "common_percentage": vocabulary_analysis["common_pct"],
                    "academic_count": vocabulary_analysis["academic_count"],
                    "academic_percentage": vocabulary_analysis["academic_pct"],
                    "advanced_count": vocabulary_analysis["advanced_count"],
                    "advanced_percentage": vocabulary_analysis["advanced_pct"]
                },
                "sophisticated_words": vocabulary_analysis["sophisticated_sample"]
            },
            "rhetoric": {
                "devices_detected": rhetoric_analysis["rhetorical_devices"],
                "device_count": rhetoric_analysis["device_count"],
                "persuasive_score": rhetoric_analysis["persuasive_score"]
            }
        }
        
        # Transform report to frontend-compatible format
        frontend_response = transform_report_for_frontend(
            report=report,
            cleaned_transcript=cleaned_transcript,
            grammar_analysis=grammar_analysis,
            fluency_analysis=fluency_analysis,
            vocabulary_analysis=vocabulary_analysis,
            rhetoric_analysis=rhetoric_analysis,
            word_count=transcription_result["word_count"],
            duration=transcription_result["duration"],
            quality_metrics=quality_metrics,
            speech_type=speech_type
        )
        
        # Clean up temporary file
        try:
            os.remove(file_path)
        except:
            pass
        
        return frontend_response
    
    except Exception as e:
        # Clean up on error
        if 'file_path' in locals():
            try:
                os.remove(file_path)
            except:
                pass
        # Print full error for debugging
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error processing audio: {str(e)}")

# LEGACY: Old validation function - disabled for hybrid architecture v3.0
# The new report_generator module handles validation internally
def _validate_response(response: dict) -> None:
    """
    Simplified validation for hybrid architecture responses
    """
    # Basic validation for hybrid system
    if not response.get("overall_score"):
        raise ValueError("Missing overall_score")
    if not response.get("grade"):
        raise ValueError("Missing grade")
    print("✅ Response validation passed")

def _generate_improvement_plan(grammar_analysis, fluency_analysis, vocabulary_analysis, vocabulary_score, rhetoric_analysis):
    """Generate personalized improvement plan"""
    plan = {
        "priorities": [],
        "suggestions": []
    }
    
    # Grammar improvements
    if grammar_analysis["error_count"] > 0:
        plan["priorities"].append("grammar")
        for error in grammar_analysis["real_grammar_errors"][:3]:  # Top 3
            plan["suggestions"].append({
                "category": "grammar",
                "issue": error["type"],
                "suggestion": error["suggestion"],
                "severity": error.get("severity", "medium")
            })
    
    # Fluency improvements
    filler_rate = fluency_analysis["filler_word_analysis"]["filler_rate"]
    if filler_rate > 0.05:  # More than 5% fillers
        plan["priorities"].append("fluency")
        plan["suggestions"].append({
            "category": "fluency",
            "issue": "filler_words",
            "suggestion": f"Reduce filler words (found {fluency_analysis['filler_word_analysis']['filler_count']} instances). Practice pausing instead of using 'um', 'like', etc.",
            "severity": "medium"
        })
    
    # Vocabulary improvements
    if vocabulary_score < 70:
        plan["priorities"].append("vocabulary")
        plan["suggestions"].append({
            "category": "vocabulary",
            "issue": "word_variety",
            "suggestion": "Increase vocabulary sophistication. Use more academic or advanced words where appropriate.",
            "severity": "medium"
        })
    
    # Positive feedback for rhetoric
    if rhetoric_analysis["device_count"] > 0:
        plan["suggestions"].append({
            "category": "rhetoric",
            "issue": "strength",
            "suggestion": f"Excellent use of rhetorical devices! Detected: {', '.join([k for k, v in rhetoric_analysis['rhetorical_devices'].items() if v])}",
            "severity": "positive"
        })
    
    return plan

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "2.0.0",
        "whisper_loaded": transcriber.model is not None,
        "spacy_loaded": grammar_detector.nlp is not None
    }

if __name__ == "__main__":
    print(">> Starting Speech Evaluation System...")
    print(">> Loading AI models (this may take a moment)...")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
