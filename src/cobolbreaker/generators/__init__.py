"""
Generator modules for CobolBreaker.

Contains components for generating documentation and
scaffolding code from analysis results.
"""

from .documentation import DocumentationGenerator
from .scaffolding import ScaffoldingGenerator

__all__ = [
    "DocumentationGenerator",
    "ScaffoldingGenerator",
]
