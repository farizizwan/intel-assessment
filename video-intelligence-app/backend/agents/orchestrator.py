"""
MCP Orchestrator for coordinating multiple agents
"""
import logging
from typing import Dict, Any, List, Optional
from .transcription_agent import TranscriptionAgent
from .vision_agent import VisionAgent
from .generation_agent import GenerationAgent
from .artifact_agent import ArtifactAgent
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class AgentOrchestrator:
    """Coordinates multiple agents via MCP-style routing"""

    def __init__(self):
        self.agents: List[BaseAgent] = []
        self.confidence_threshold = 0.7
        self.video_cache: Dict[str, Dict[str, Any]] = {}
        self._initialize_agents()

    def _initialize_agents(self):
        """Initialize all agents"""
        logger.info("Initializing agent orchestrator...")

        self.transcription_agent = TranscriptionAgent(model_size="base")
        self.vision_agent = VisionAgent()
        self.generation_agent = GenerationAgent()
        self.artifact_agent = ArtifactAgent()

        self.agents = [
            self.transcription_agent,
            self.vision_agent,
            self.generation_agent,
            self.artifact_agent
        ]

        logger.info(f"Initialized {len(self.agents)} agents")

    def process_video(self, video_path: str, video_id: str) -> Dict[str, Any]:
        """
        Process video through transcription and vision agents

        Args:
            video_path: Path to video file
            video_id: Unique video identifier

        Returns:
            Combined results from all processing agents
        """
        logger.info(f"Processing video: {video_id}")

        results = {
            "video_id": video_id,
            "transcription": None,
            "visual_analysis": None,
            "success": False
        }

        try:
            # Run transcription
            logger.info("Running transcription...")
            transcription_result = self.transcription_agent.process({
                "video_path": video_path
            })

            if transcription_result["success"]:
                results["transcription"] = transcription_result["data"]
                logger.info("Transcription completed")
            else:
                logger.warning(f"Transcription failed: {transcription_result['message']}")

            # Run vision analysis
            logger.info("Running vision analysis...")
            vision_result = self.vision_agent.process({
                "video_path": video_path,
                "extract_frames": True,
                "detect_objects": True,
                "detect_text": True
            })

            if vision_result["success"]:
                results["visual_analysis"] = vision_result["data"]
                logger.info("Vision analysis completed")
            else:
                logger.warning(f"Vision analysis failed: {vision_result['message']}")

            results["success"] = True

            # Cache results for future queries
            self.video_cache[video_id] = results

            logger.info(f"Video processing completed: {video_id}")

        except Exception as e:
            logger.error(f"Video processing error: {e}")
            results["error"] = str(e)

        return results

    def route_query(self, query: str, session_id: str,
                   video_data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Route user query to appropriate agent(s)

        Args:
            query: User's natural language query
            session_id: Session identifier
            video_data: Cached video processing results

        Returns:
            Response from selected agent(s)
        """
        logger.info(f"Routing query: {query[:50]}...")

        # Calculate confidence scores for each agent
        agent_scores = []
        for agent in self.agents:
            confidence = agent.can_handle(query)
            agent_scores.append({
                "agent": agent,
                "confidence": confidence,
                "name": agent.name
            })

        # Sort by confidence
        agent_scores.sort(key=lambda x: x["confidence"], reverse=True)

        best_agent = agent_scores[0]
        logger.info(f"Selected agent: {best_agent['name']} (confidence: {best_agent['confidence']:.2f})")

        # Check if confidence is too low
        if best_agent["confidence"] < self.confidence_threshold:
            # Multiple agents might be needed or query is unclear
            return self._handle_ambiguous_query(query, agent_scores, video_data)

        # Route to best agent
        return self._execute_agent(best_agent["agent"], query, video_data, session_id)

    def _execute_agent(self, agent: BaseAgent, query: str,
                      video_data: Optional[Dict[str, Any]],
                      session_id: str) -> Dict[str, Any]:
        """Execute specific agent with query"""
        try:
            # Prepare input based on agent type
            if isinstance(agent, GenerationAgent):
                # Generation agent needs video data
                input_data = {
                    "task": self._extract_task(query),
                    "transcription": video_data.get("transcription", {}).get("transcription", "") if video_data else "",
                    "visual_data": video_data.get("visual_analysis", {}) if video_data else {},
                    "context": query
                }
                result = agent.process(input_data)

            elif isinstance(agent, ArtifactAgent):
                # Artifact agent needs content to generate
                # First, get content from generation agent
                content = self._get_content_for_artifact(query, video_data)

                artifact_type = "pdf"
                if "powerpoint" in query.lower() or "ppt" in query.lower() or "presentation" in query.lower():
                    artifact_type = "ppt"

                input_data = {
                    "artifact_type": artifact_type,
                    "content": content,
                    "title": "Video Analysis Report",
                    "images": video_data.get("visual_analysis", {}).get("key_frames", [])[:3] if video_data else [],
                    "session_id": session_id
                }
                result = agent.process(input_data)

            else:
                # Direct query to agent
                result = {
                    "success": True,
                    "data": {"response": f"Agent {agent.name} processed your query"},
                    "message": "Query processed",
                    "agent_name": agent.name
                }

            # Add clarification questions if needed
            clarifications = agent.get_clarification_questions(query)
            if clarifications:
                result["clarification_questions"] = clarifications

            return result

        except Exception as e:
            logger.error(f"Agent execution error: {e}")
            return {
                "success": False,
                "message": f"Error executing agent: {str(e)}",
                "agent_name": agent.name
            }

    def _handle_ambiguous_query(self, query: str, agent_scores: List[Dict],
                               video_data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Handle queries that don't have a clear agent match"""
        logger.info("Handling ambiguous query")

        # Check if multiple agents have similar confidence
        top_agents = [a for a in agent_scores if a["confidence"] > 0.5]

        if len(top_agents) > 1:
            # Multiple agents could handle this
            agent_names = [a["name"] for a in top_agents]
            clarifications = [
                f"Your query could be handled by multiple agents ({', '.join(agent_names)}).",
                "Could you be more specific about what you'd like to know?"
            ]

            return {
                "success": True,
                "data": {
                    "response": "I need some clarification to better assist you.",
                    "suggested_agents": agent_names
                },
                "message": "Clarification needed",
                "agent_name": "Orchestrator",
                "clarification_questions": clarifications,
                "confidence": 0.5
            }

        # Default to generation agent as fallback
        return self._execute_agent(self.generation_agent, query, video_data, "default")

    def _extract_task(self, query: str) -> str:
        """Extract task type from query"""
        query_lower = query.lower()

        if "summarize" in query_lower or "summary" in query_lower:
            return "summarize"
        elif "insight" in query_lower:
            return "insights"
        elif "bullet" in query_lower or "key point" in query_lower:
            return "bullets"
        elif "question" in query_lower:
            return "questions"
        else:
            return "general"

    def _get_content_for_artifact(self, query: str,
                                  video_data: Optional[Dict[str, Any]]) -> str:
        """Generate content for artifact creation"""
        # Use generation agent to create content
        gen_result = self.generation_agent.process({
            "task": "summarize",
            "transcription": video_data.get("transcription", {}).get("transcription", "") if video_data else "",
            "visual_data": video_data.get("visual_analysis", {}) if video_data else {},
            "context": "Generating content for document"
        })

        if gen_result["success"]:
            return gen_result["data"]["generated_content"]
        else:
            return "Error generating content for document"

    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents"""
        return {
            "total_agents": len(self.agents),
            "agents": [
                {
                    "name": agent.name,
                    "type": agent.__class__.__name__,
                    "status": "ready"
                }
                for agent in self.agents
            ],
            "cached_videos": len(self.video_cache)
        }
