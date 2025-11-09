"""
Base agent class for all AI agents
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base class for all AI agents"""

    def __init__(self, name: str):
        self.name = name
        self.confidence_threshold = 0.7
        logger.info(f"Initialized {name} agent")

    @abstractmethod
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process input and return results

        Args:
            input_data: Dictionary containing input parameters

        Returns:
            Dictionary with results and metadata
        """
        pass

    @abstractmethod
    def can_handle(self, query: str) -> float:
        """
        Determine if this agent can handle the query

        Args:
            query: User query string

        Returns:
            Confidence score (0.0 - 1.0)
        """
        pass

    def get_clarification_questions(self, query: str) -> List[str]:
        """
        Generate clarification questions if needed

        Args:
            query: User query string

        Returns:
            List of clarification questions
        """
        return []

    def _validate_input(self, input_data: Dict[str, Any], required_keys: List[str]) -> bool:
        """Validate input data has required keys"""
        for key in required_keys:
            if key not in input_data:
                logger.error(f"Missing required key: {key}")
                return False
        return True


class AgentResponse:
    """Standardized agent response"""

    def __init__(self, success: bool, data: Any = None, message: str = "",
                 confidence: float = 1.0, agent_name: str = ""):
        self.success = success
        self.data = data
        self.message = message
        self.confidence = confidence
        self.agent_name = agent_name

    def to_dict(self) -> Dict[str, Any]:
        return {
            "success": self.success,
            "data": self.data,
            "message": self.message,
            "confidence": self.confidence,
            "agent_name": self.agent_name
        }
