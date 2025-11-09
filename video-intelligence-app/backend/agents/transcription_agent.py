"""
Transcription Agent using Whisper model
"""
import os
import logging
from typing import Dict, Any
from .base_agent import BaseAgent, AgentResponse

logger = logging.getLogger(__name__)


class TranscriptionAgent(BaseAgent):
    """Agent for transcribing audio from videos"""

    def __init__(self, model_size: str = "base"):
        super().__init__("Transcription")
        self.model_size = model_size
        self.model = None
        self._load_model()

    def _load_model(self):
        """Load Whisper model"""
        try:
            import whisper
            logger.info(f"Loading Whisper {self.model_size} model...")
            self.model = whisper.load_model(self.model_size)
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            logger.info("Will use mock transcription for testing")
            self.model = None

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transcribe audio from video

        Args:
            input_data: {
                "video_path": str,  # Path to video file
                "language": str,    # Optional language hint
            }

        Returns:
            {
                "transcription": str,
                "language": str,
                "segments": list,
            }
        """
        if not self._validate_input(input_data, ["video_path"]):
            return AgentResponse(
                success=False,
                message="Missing video_path",
                agent_name=self.name
            ).to_dict()

        video_path = input_data["video_path"]
        language = input_data.get("language", None)

        try:
            if self.model is None:
                # Mock transcription for testing
                return AgentResponse(
                    success=True,
                    data={
                        "transcription": "This is a mock transcription. The actual Whisper model will provide real transcriptions.",
                        "language": "en",
                        "segments": []
                    },
                    message="Transcription completed (mock mode)",
                    confidence=1.0,
                    agent_name=self.name
                ).to_dict()

            # Extract audio and transcribe
            logger.info(f"Transcribing video: {video_path}")
            result = self.model.transcribe(
                video_path,
                language=language,
                fp16=False  # Use FP32 for compatibility
            )

            transcription_text = result["text"]
            detected_language = result.get("language", "unknown")
            segments = result.get("segments", [])

            logger.info(f"Transcription completed. Language: {detected_language}")

            return AgentResponse(
                success=True,
                data={
                    "transcription": transcription_text,
                    "language": detected_language,
                    "segments": segments
                },
                message="Transcription completed successfully",
                confidence=1.0,
                agent_name=self.name
            ).to_dict()

        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            return AgentResponse(
                success=False,
                message=f"Transcription error: {str(e)}",
                agent_name=self.name
            ).to_dict()

    def can_handle(self, query: str) -> float:
        """Check if query is related to transcription"""
        transcription_keywords = [
            "transcribe", "transcript", "what was said",
            "audio", "speech", "spoken", "said"
        ]

        query_lower = query.lower()
        for keyword in transcription_keywords:
            if keyword in query_lower:
                return 0.9

        return 0.1

    def extract_audio(self, video_path: str, audio_path: str) -> bool:
        """Extract audio from video file"""
        try:
            import moviepy.editor as mp
            video = mp.VideoFileClip(video_path)
            video.audio.write_audiofile(audio_path, logger=None)
            video.close()
            return True
        except Exception as e:
            logger.error(f"Audio extraction failed: {e}")
            return False
