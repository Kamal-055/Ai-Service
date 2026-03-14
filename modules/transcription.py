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
        Available sizes: tiny, base, small, medium, large
        """
        print(f"Loading Whisper model: {model_size}...")
        self.model = whisper.load_model(model_size)
        print("OK - Whisper model loaded successfully")
    
    def transcribe(self, audio_path):
        """
        Transcribe audio file to text
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            dict with transcript, duration, word_count, and metadata
        """
        try:
            # Transcribe with word-level timestamps
            result = self.model.transcribe(
                audio_path,
                word_timestamps=True,
                verbose=False
            )
            
            transcript = result["text"].strip()
            
            # Calculate duration (in seconds)
            duration = result.get("segments", [{}])[-1].get("end", 0) if result.get("segments") else 0
            
            # Count words
            word_count = len(transcript.split())
            
            # Extract word-level data if available
            words_with_timestamps = []
            if "segments" in result:
                for segment in result["segments"]:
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
            words_with_timestamps: List of word dictionaries with timestamps
            threshold: Minimum pause duration in seconds
            
        Returns:
            List of pause information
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
