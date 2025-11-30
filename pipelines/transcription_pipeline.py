"""Pipeline for transcribing customer interactions."""

import logging
from typing import List, Dict, Any, Optional
from pathlib import Path
import json

logger = logging.getLogger(__name__)


class TranscriptionPipeline:
    """Pipeline for transcribing audio/video to text."""
    
    def __init__(self, use_azure: bool = True):
        self.use_azure = use_azure
        self._azure_client = None
    
    @property
    def azure_speech_client(self):
        """Lazy initialization of Azure Speech client."""
        if self._azure_client is None and self.use_azure:
            try:
                import azure.cognitiveservices.speech as speechsdk
                speech_key = os.getenv("AZURE_SPEECH_KEY")
                service_region = os.getenv("AZURE_SPEECH_REGION", "eastus")
                
                if speech_key:
                    speech_config = speechsdk.SpeechConfig(
                        subscription=speech_key,
                        region=service_region
                    )
                    self._azure_client = speech_config
                    logger.info("Initialized Azure Speech client")
                else:
                    logger.warning("Azure Speech key not found")
            except Exception as e:
                logger.warning(f"Azure Speech initialization failed: {e}")
        return self._azure_client
    
    def transcribe_audio(
        self,
        audio_path: str,
        language: str = "en-US",
        output_format: str = "json"
    ) -> Dict[str, Any]:
        """Transcribe audio file to text."""
        import os
        
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        if self.use_azure and self.azure_speech_client:
            return self._transcribe_with_azure(audio_path, language)
        else:
            # Fallback to local transcription (e.g., whisper)
            return self._transcribe_with_whisper(audio_path, language)
    
    def _transcribe_with_azure(
        self,
        audio_path: str,
        language: str
    ) -> Dict[str, Any]:
        """Transcribe using Azure Speech Services."""
        try:
            import os
            import azure.cognitiveservices.speech as speechsdk
            
            audio_config = speechsdk.audio.AudioConfig(filename=audio_path)
            speech_recognizer = speechsdk.SpeechRecognizer(
                speech_config=self._azure_client,
                audio_config=audio_config,
                language=language
            )
            
            result = speech_recognizer.recognize_once()
            
            if result.reason == speechsdk.ResultReason.RecognizedSpeech:
                return {
                    "text": result.text,
                    "confidence": 1.0,
                    "language": language,
                    "provider": "azure"
                }
            else:
                logger.warning(f"Transcription failed: {result.reason}")
                return {
                    "text": "",
                    "confidence": 0.0,
                    "error": str(result.reason),
                    "provider": "azure"
                }
        except Exception as e:
            logger.error(f"Azure transcription failed: {e}")
            raise
    
    def _transcribe_with_whisper(
        self,
        audio_path: str,
        language: str
    ) -> Dict[str, Any]:
        """Transcribe using local Whisper model (fallback)."""
        try:
            import whisper
            model = whisper.load_model("base")
            result = model.transcribe(audio_path, language=language[:2])
            
            return {
                "text": result["text"],
                "confidence": 0.9,  # Whisper doesn't provide confidence directly
                "language": language,
                "segments": result.get("segments", []),
                "provider": "whisper"
            }
        except ImportError:
            logger.warning("Whisper not installed, returning placeholder")
            return {
                "text": "[Transcription placeholder - install whisper or configure Azure]",
                "confidence": 0.0,
                "provider": "none"
            }
        except Exception as e:
            logger.error(f"Whisper transcription failed: {e}")
            raise
    
    def batch_transcribe(
        self,
        audio_files: List[str],
        language: str = "en-US"
    ) -> List[Dict[str, Any]]:
        """Transcribe multiple audio files."""
        results = []
        for audio_file in audio_files:
            try:
                result = self.transcribe_audio(audio_file, language)
                result["file"] = audio_file
                results.append(result)
            except Exception as e:
                logger.error(f"Failed to transcribe {audio_file}: {e}")
                results.append({
                    "file": audio_file,
                    "error": str(e)
                })
        
        return results
    
    def extract_speakers(self, transcription: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract speaker information from transcription (if available)."""
        # This would use speaker diarization if available
        segments = transcription.get("segments", [])
        speakers = []
        
        for segment in segments:
            speaker_id = segment.get("speaker", "unknown")
            speakers.append({
                "speaker": speaker_id,
                "text": segment.get("text", ""),
                "start": segment.get("start", 0),
                "end": segment.get("end", 0)
            })
        
        return speakers

