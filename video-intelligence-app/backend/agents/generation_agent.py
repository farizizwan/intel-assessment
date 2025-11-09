"""
Generation Agent for creating summaries and content
"""
import logging
from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentResponse

logger = logging.getLogger(__name__)


class GenerationAgent(BaseAgent):
    """Agent for generating summaries, insights, and content"""

    def __init__(self):
        super().__init__("Generation")
        self.model = None
        self._load_model()

    def _load_model(self):
        """Load text generation model"""
        try:
            # For production, use a small local LLM or summarization model
            # e.g., FLAN-T5, GPT-2, or similar
            logger.info("Generation model initialized")
            self.model = "text-generation"  # Placeholder
        except Exception as e:
            logger.error(f"Failed to load generation model: {e}")
            self.model = None

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate content based on video analysis

        Args:
            input_data: {
                "task": str,  # "summarize", "insights", "bullets", etc.
                "transcription": str,
                "visual_data": dict,
                "context": str,
            }

        Returns:
            {
                "generated_content": str,
                "content_type": str,
                "metadata": dict,
            }
        """
        if not self._validate_input(input_data, ["task"]):
            return AgentResponse(
                success=False,
                message="Missing task type",
                agent_name=self.name
            ).to_dict()

        task = input_data["task"]
        transcription = input_data.get("transcription", "")
        visual_data = input_data.get("visual_data", {})
        context = input_data.get("context", "")

        try:
            logger.info(f"Generating content for task: {task}")

            if task == "summarize":
                content = self._generate_summary(transcription, visual_data, context)
            elif task == "insights":
                content = self._generate_insights(transcription, visual_data)
            elif task == "bullets":
                content = self._generate_bullet_points(transcription, visual_data)
            elif task == "questions":
                content = self._generate_questions(transcription, visual_data)
            else:
                content = self._generate_general(task, transcription, visual_data, context)

            return AgentResponse(
                success=True,
                data={
                    "generated_content": content,
                    "content_type": task,
                    "metadata": {
                        "sources": ["transcription", "visual_analysis"],
                        "confidence": 0.8
                    }
                },
                message="Content generated successfully",
                confidence=0.8,
                agent_name=self.name
            ).to_dict()

        except Exception as e:
            logger.error(f"Generation failed: {e}")
            return AgentResponse(
                success=False,
                message=f"Generation error: {str(e)}",
                agent_name=self.name
            ).to_dict()

    def can_handle(self, query: str) -> float:
        """Check if query is related to content generation"""
        generation_keywords = [
            "summarize", "summary", "create", "generate", "write",
            "explain", "describe", "tell me about", "insights",
            "key points", "bullets", "outline"
        ]

        query_lower = query.lower()
        for keyword in generation_keywords:
            if keyword in query_lower:
                return 0.9

        return 0.3  # Default moderate confidence as fallback

    def _generate_summary(self, transcription: str, visual_data: Dict,
                         context: str = "") -> str:
        """Generate a summary of the video content"""
        summary_parts = []

        if transcription:
            # Extract key sentences (simple approach)
            sentences = transcription.split('.')
            key_sentences = sentences[:3] if len(sentences) > 3 else sentences
            summary_parts.append("**Spoken Content:**")
            summary_parts.append(' '.join(key_sentences))

        if visual_data.get("detected_objects"):
            summary_parts.append("\n**Visual Elements:**")
            objects = visual_data["detected_objects"]
            summary_parts.append(f"The video shows: {', '.join(objects[:5])}")

        if visual_data.get("scene_descriptions"):
            summary_parts.append("\n**Scenes:**")
            for desc in visual_data["scene_descriptions"][:2]:
                summary_parts.append(f"- {desc}")

        if not summary_parts:
            return "No content available for summary."

        return '\n'.join(summary_parts)

    def _generate_insights(self, transcription: str, visual_data: Dict) -> str:
        """Generate insights from the video"""
        insights = ["**Key Insights:**\n"]

        # Simple keyword-based insights
        if transcription:
            words = transcription.lower().split()
            word_count = len(words)

            insights.append(f"1. Video contains approximately {word_count} spoken words")

            # Look for action words
            action_words = ["demonstrate", "show", "explain", "discuss", "present"]
            found_actions = [w for w in action_words if w in transcription.lower()]
            if found_actions:
                insights.append(f"2. Content includes: {', '.join(found_actions)}")

        if visual_data.get("detected_objects"):
            insights.append(f"3. Visual focus on: {', '.join(visual_data['detected_objects'][:3])}")

        insights.append("\n*Note: These insights are based on automated analysis*")

        return '\n'.join(insights)

    def _generate_bullet_points(self, transcription: str, visual_data: Dict) -> str:
        """Generate bullet points from content"""
        bullets = ["**Key Points:**\n"]

        if transcription:
            # Split into sentences and create bullets
            sentences = [s.strip() for s in transcription.split('.') if s.strip()]
            for i, sentence in enumerate(sentences[:5], 1):
                bullets.append(f"{i}. {sentence}")

        if visual_data.get("detected_objects"):
            bullets.append(f"\n**Visual Elements:** {', '.join(visual_data['detected_objects'])}")

        return '\n'.join(bullets)

    def _generate_questions(self, transcription: str, visual_data: Dict) -> str:
        """Generate relevant questions about the content"""
        questions = [
            "**Suggested Questions:**\n",
            "1. What are the main topics discussed in this video?",
            "2. Can you provide more details about the visual elements?",
            "3. What are the key takeaways from this content?"
        ]

        if visual_data.get("detected_objects"):
            if "graph" in str(visual_data["detected_objects"]).lower():
                questions.append("4. What data is shown in the graphs?")
            if "screen" in str(visual_data["detected_objects"]).lower():
                questions.append("4. What information is displayed on screen?")

        return '\n'.join(questions)

    def _generate_general(self, task: str, transcription: str,
                         visual_data: Dict, context: str) -> str:
        """Handle general generation requests"""
        response_parts = [f"**Response to: {task}**\n"]

        if transcription:
            response_parts.append(f"Based on the transcription: {transcription[:200]}...")

        if visual_data:
            response_parts.append(f"\nVisual context: {visual_data.get('detected_objects', [])}")

        if context:
            response_parts.append(f"\nAdditional context: {context}")

        return '\n'.join(response_parts)
