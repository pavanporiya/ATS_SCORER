"""
LLM client — abstract base for Large Language Model integration.

Provides a provider-agnostic interface for interacting with LLMs.
Concrete implementations will support OpenAI, Anthropic, etc.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class LLMClient(ABC):
    """Abstract base class for LLM provider integration.

    Subclasses must implement the generate() method for their
    specific provider (OpenAI, Anthropic, local models, etc.).

    Usage:
        client = OpenAIClient(api_key="...", model="gpt-4o-mini")
        response = client.generate(prompt="Analyze this resume...")
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a completion from the LLM.

        Args:
            prompt: The input prompt to send to the LLM.

        Returns:
            The generated text response.

        Raises:
            app.core.exceptions.AIServiceException: If the LLM call fails.
        """
        ...

    @abstractmethod
    def generate_structured(self, prompt: str, response_schema: dict) -> dict:
        """Generate a structured (JSON) completion from the LLM.

        Args:
            prompt: The input prompt to send to the LLM.
            response_schema: Expected JSON schema for the response.

        Returns:
            Parsed dictionary matching the response schema.

        Raises:
            app.core.exceptions.AIServiceException: If the LLM call fails.
        """
        ...
