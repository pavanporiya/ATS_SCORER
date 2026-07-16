"""
Parser interface defining the base contract for all file parsers.
"""

from abc import ABC, abstractmethod


class ResumeParserInterface(ABC):
    """Base interface for parsing resume documents and extracting raw text."""

    @abstractmethod
    def parse(self, file_bytes: bytes) -> str:
        """Parse raw file bytes and extract raw text content.

        Args:
            file_bytes: The raw binary data of the file.

        Returns:
            The extracted raw text as a string.

        Raises:
            app.core.exceptions.ParsingException: If parsing fails or the file is corrupted.
        """
        pass
