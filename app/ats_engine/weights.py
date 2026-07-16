"""
ATS scoring weights configuration.

Defines the relative importance of each scoring category.
Weights should sum to 1.0 for normalized scoring.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ScoringWeights:
    """Immutable configuration for ATS scoring category weights.

    All weights should sum to 1.0.
    """

    keywords: float = 0.25
    formatting: float = 0.15
    sections: float = 0.15
    grammar: float = 0.10
    skills: float = 0.15
    experience: float = 0.10
    education: float = 0.10


# Default weights used when no custom configuration is provided.
DEFAULT_WEIGHTS = ScoringWeights()
