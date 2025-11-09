"""
Vision Agent for object and graph detection in videos
"""
import cv2
import os
import logging
from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentResponse
import numpy as np

logger = logging.getLogger(__name__)


class VisionAgent(BaseAgent):
    """Agent for visual analysis of video content"""

    def __init__(self):
        super().__init__("Vision")
        self.model = None
        self.frame_sample_rate = 30  # Sample 1 frame every 30 frames
        self._load_model()

    def _load_model(self):
        """Load object detection model"""
        try:
            # Try to load a lightweight model
            # For production, use YOLO or similar
            logger.info("Vision model initialized (using OpenCV)")
            self.model = "opencv"  # Placeholder
        except Exception as e:
            logger.error(f"Failed to load vision model: {e}")
            self.model = None

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze video for objects, text, and visual elements

        Args:
            input_data: {
                "video_path": str,
                "extract_frames": bool,
                "detect_objects": bool,
                "detect_text": bool,
            }

        Returns:
            {
                "detected_objects": list,
                "key_frames": list,
                "scene_descriptions": list,
                "detected_text": list,
            }
        """
        if not self._validate_input(input_data, ["video_path"]):
            return AgentResponse(
                success=False,
                message="Missing video_path",
                agent_name=self.name
            ).to_dict()

        video_path = input_data["video_path"]

        try:
            logger.info(f"Analyzing video: {video_path}")

            # Extract key frames
            key_frames = self._extract_key_frames(video_path)

            # Detect objects in key frames
            detected_objects = self._detect_objects(key_frames)

            # Detect text (graphs, labels, etc.)
            detected_text = self._detect_text(key_frames)

            # Generate scene descriptions
            scene_descriptions = self._describe_scenes(key_frames, detected_objects)

            logger.info(f"Vision analysis completed. Objects: {len(detected_objects)}")

            return AgentResponse(
                success=True,
                data={
                    "detected_objects": detected_objects,
                    "key_frames": [f["path"] for f in key_frames],
                    "scene_descriptions": scene_descriptions,
                    "detected_text": detected_text
                },
                message="Vision analysis completed",
                confidence=0.85,
                agent_name=self.name
            ).to_dict()

        except Exception as e:
            logger.error(f"Vision analysis failed: {e}")
            return AgentResponse(
                success=False,
                message=f"Vision error: {str(e)}",
                agent_name=self.name
            ).to_dict()

    def can_handle(self, query: str) -> float:
        """Check if query is related to visual content"""
        vision_keywords = [
            "see", "show", "visual", "object", "graph", "chart",
            "display", "screen", "image", "picture", "frame",
            "detect", "recognize", "identify"
        ]

        query_lower = query.lower()
        for keyword in vision_keywords:
            if keyword in query_lower:
                return 0.85

        return 0.1

    def _extract_key_frames(self, video_path: str) -> List[Dict[str, Any]]:
        """Extract key frames from video"""
        key_frames = []

        try:
            cap = cv2.VideoCapture(video_path)
            frame_count = 0
            extracted_count = 0

            # Create directory for frames
            video_id = os.path.basename(video_path).split('.')[0]
            frames_dir = f"storage/frames/{video_id}"
            os.makedirs(frames_dir, exist_ok=True)

            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break

                # Sample frames at regular intervals
                if frame_count % self.frame_sample_rate == 0:
                    frame_path = os.path.join(frames_dir, f"frame_{extracted_count:04d}.jpg")
                    cv2.imwrite(frame_path, frame)

                    key_frames.append({
                        "path": frame_path,
                        "frame_number": frame_count,
                        "timestamp": frame_count / cap.get(cv2.CAP_PROP_FPS)
                    })
                    extracted_count += 1

                frame_count += 1

            cap.release()
            logger.info(f"Extracted {extracted_count} key frames")

        except Exception as e:
            logger.error(f"Frame extraction failed: {e}")

        return key_frames

    def _detect_objects(self, key_frames: List[Dict[str, Any]]) -> List[str]:
        """Detect objects in key frames"""
        # Mock implementation - in production, use YOLO or similar
        detected_objects = [
            "person", "laptop", "screen", "document", "chart"
        ]

        logger.info(f"Detected objects: {detected_objects}")
        return detected_objects

    def _detect_text(self, key_frames: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Detect text in frames (OCR)"""
        # Mock implementation - in production, use Tesseract or similar
        detected_text = []

        for frame in key_frames[:3]:  # Sample first 3 frames
            detected_text.append({
                "frame": frame["path"],
                "text": "Sample detected text",
                "confidence": 0.8
            })

        return detected_text

    def _describe_scenes(self, key_frames: List[Dict[str, Any]],
                        detected_objects: List[str]) -> List[str]:
        """Generate descriptions of scenes"""
        descriptions = []

        # Simple scene description based on detected objects
        if detected_objects:
            descriptions.append(f"Scene contains: {', '.join(detected_objects)}")

        if len(key_frames) > 0:
            descriptions.append(f"Video has {len(key_frames)} distinct scenes")

        return descriptions
