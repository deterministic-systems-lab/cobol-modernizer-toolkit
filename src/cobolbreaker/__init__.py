"""
CobolBreaker: Legacy Modernization Engine

A specialized ETL pipeline designed to ingest legacy COBOL source code,
analyze its structure, enrich it with semantic understanding via LLMs,
and output modern documentation and migration scaffolding.
"""

__version__ = "0.1.0"
__author__ = "CobolBreaker Team"
__email__ = "cobolbreaker@deterministic-systems-lab.org"

from .core.preprocessor import Preprocessor
from .core.parser import CobolParser
from .core.analyzer import GraphAnalyzer
from .core.graph import ControlFlowGraph
from .llm.client import LLMClient
from .llm.cache import LLMPromptCache
from .generators.documentation import DocumentationGenerator
from .generators.scaffolding import ScaffoldingGenerator
from .models import Program, AnalysisResult

__all__ = [
    "CobolBreaker",
    "Preprocessor",
    "CobolParser", 
    "GraphAnalyzer",
    "ControlFlowGraph",
    "LLMClient",
    "LLMPromptCache",
    "DocumentationGenerator",
    "ScaffoldingGenerator",
    "Program",
    "AnalysisResult",
]
