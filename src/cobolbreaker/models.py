"""
Data models for CobolBreaker.

Defines the core data structures used throughout the application
for representing COBOL programs, analysis results, and metadata.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Union
from enum import Enum


class VariableType(Enum):
    """COBOL variable types."""
    ALPHANUMERIC = "X"
    NUMERIC = "9"
    SIGNED_NUMERIC = "S9"
    DECIMAL = "9V9"
    SIGNED_DECIMAL = "S9V9"
    COMP = "COMP"
    COMP3 = "COMP-3"
    COMP5 = "COMP-5"


class DivisionType(Enum):
    """COBOL division types."""
    IDENTIFICATION = "IDENTIFICATION DIVISION"
    ENVIRONMENT = "ENVIRONMENT DIVISION"
    DATA = "DATA DIVISION"
    PROCEDURE = "PROCEDURE DIVISION"


@dataclass
class Variable:
    """Represents a COBOL variable definition."""
    name: str
    pic_clause: str
    type: str
    usage: Optional[str] = None
    occurs: Optional[int] = None
    redefines: Optional[str] = None
    values: List[str] = field(default_factory=list)  # 88-level values
    description: Optional[str] = None
    line_number: Optional[int] = None
    parent_group: Optional[str] = None
    level: int = 1
    
    def is_array(self) -> bool:
        """Check if variable is an array (OCCURS clause)."""
        return self.occurs is not None and self.occurs > 1
    
    def is_group_item(self) -> bool:
        """Check if variable is a group item."""
        return self.pic_clause == "" or self.pic_clause is None
    
    def get_display_name(self) -> str:
        """Get formatted display name."""
        return self.name.replace("-", " ").title()


@dataclass
class BusinessRule:
    """Represents an extracted business rule."""
    rule_id: str
    description: str
    rule_type: str  # validation, calculation, transformation, etc.
    conditions: List[str] = field(default_factory=list)
    actions: List[str] = field(default_factory=list)
    confidence: float = 1.0
    source_paragraph: Optional[str] = None


@dataclass
class Paragraph:
    """Represents a COBOL paragraph."""
    name: str
    code: str
    summary: Optional[str] = None
    business_rules: List[BusinessRule] = field(default_factory=list)
    read_vars: List[str] = field(default_factory=list)
    write_vars: List[str] = field(default_factory=list)
    calls: List[str] = field(default_factory=list)
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    complexity_score: int = 0
    section: Optional[str] = None
    
    def get_clean_name(self) -> str:
        """Get paragraph name without special characters."""
        return self.name.replace("-", " ").strip()
    
    def has_business_logic(self) -> bool:
        """Check if paragraph contains business logic."""
        return len(self.business_rules) > 0 or len(self.read_vars) > 0


@dataclass
class Section:
    """Represents a COBOL section."""
    name: str
    paragraphs: List[Paragraph] = field(default_factory=list)
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    division: Optional[str] = None
    
    def get_paragraph_count(self) -> int:
        """Get number of paragraphs in section."""
        return len(self.paragraphs)
    
    def get_total_complexity(self) -> int:
        """Get total complexity score for all paragraphs."""
        return sum(p.complexity_score for p in self.paragraphs)


@dataclass
class Division:
    """Represents a COBOL division."""
    name: str
    type: DivisionType
    sections: List[Section] = field(default_factory=list)
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    
    def get_section_count(self) -> int:
        """Get number of sections in division."""
        return len(self.sections)
    
    def is_procedure_division(self) -> bool:
        """Check if this is the PROCEDURE DIVISION."""
        return self.type == DivisionType.PROCEDURE


@dataclass
class Copybook:
    """Represents a COBOL copybook."""
    name: str
    content: str
    file_path: str
    variables: Dict[str, Variable] = field(default_factory=dict)
    dependencies: List[str] = field(default_factory=list)
    last_modified: Optional[datetime] = None
    
    def get_variable_count(self) -> int:
        """Get number of variables defined in copybook."""
        return len(self.variables)


@dataclass
class FileOperation:
    """Represents a file I/O operation."""
    operation_type: str  # READ, WRITE, REWRITE, DELETE
    file_name: str
    record_name: Optional[str] = None
    access_mode: Optional[str] = None
    organization: Optional[str] = None
    line_number: Optional[int] = None


@dataclass
class ProgramCall:
    """Represents a CALL or GO TO statement."""
    call_type: str  # CALL, GO TO, PERFORM
    target: str
    parameters: List[str] = field(default_factory=list)
    is_conditional: bool = False
    line_number: Optional[int] = None


@dataclass
class ControlFlowNode:
    """Represents a node in the control flow graph."""
    id: str
    label: str
    node_type: str  # paragraph, section, decision, etc.
    line_start: Optional[int] = None
    line_end: Optional[int] = None
    complexity: int = 0
    metadata: Dict[str, any] = field(default_factory=dict)


@dataclass
class ControlFlowEdge:
    """Represents an edge in the control flow graph."""
    from_node: str
    to_node: str
    edge_type: str  # fall-through, perform, goto, conditional
    condition: Optional[str] = None
    metadata: Dict[str, any] = field(default_factory=dict)


@dataclass
class Program:
    """Represents a complete COBOL program."""
    program_id: str
    program_name: str
    description: Optional[str] = None
    divisions: List[Division] = field(default_factory=list)
    variables: Dict[str, Variable] = field(default_factory=dict)
    copybooks: List[Copybook] = field(default_factory=list)
    file_operations: List[FileOperation] = field(default_factory=list)
    program_calls: List[ProgramCall] = field(default_factory=list)
    control_flow_nodes: List[ControlFlowNode] = field(default_factory=list)
    control_flow_edges: List[ControlFlowEdge] = field(default_factory=list)
    file_path: Optional[str] = None
    last_analyzed: Optional[datetime] = None
    
    def get_division(self, division_type: DivisionType) -> Optional[Division]:
        """Get a specific division by type."""
        for division in self.divisions:
            if division.type == division_type:
                return division
        return None
    
    def get_procedure_division(self) -> Optional[Division]:
        """Get the PROCEDURE DIVISION."""
        return self.get_division(DivisionType.PROCEDURE)
    
    def get_data_division(self) -> Optional[Division]:
        """Get the DATA DIVISION."""
        return self.get_division(DivisionType.DATA)
    
    def get_all_paragraphs(self) -> List[Paragraph]:
        """Get all paragraphs from the PROCEDURE DIVISION."""
        paragraphs = []
        proc_div = self.get_procedure_division()
        if proc_div:
            for section in proc_div.sections:
                paragraphs.extend(section.paragraphs)
        return paragraphs
    
    def get_variable_count(self) -> int:
        """Get total number of variables."""
        return len(self.variables)
    
    def get_complexity_score(self) -> int:
        """Calculate overall complexity score."""
        return sum(p.complexity_score for p in self.get_all_paragraphs())
    
    def has_copybooks(self) -> bool:
        """Check if program uses copybooks."""
        return len(self.copybooks) > 0


@dataclass
class Metrics:
    """Analysis metrics for a project or program."""
    total_programs: int = 0
    total_lines: int = 0
    total_variables: int = 0
    total_copybooks: int = 0
    avg_complexity: float = 0.0
    parsing_errors: int = 0
    llm_api_calls: int = 0
    cache_hits: int = 0
    cache_misses: int = 0
    processing_time: float = 0.0
    file_count: int = 0
    
    def get_cache_hit_rate(self) -> float:
        """Calculate cache hit rate."""
        total_requests = self.cache_hits + self.cache_misses
        if total_requests == 0:
            return 0.0
        return (self.cache_hits / total_requests) * 100
    
    def get_avg_lines_per_program(self) -> float:
        """Calculate average lines per program."""
        if self.total_programs == 0:
            return 0.0
        return self.total_lines / self.total_programs


@dataclass
class AnalysisResult:
    """Complete analysis result for a COBOL project."""
    project_name: str
    programs: List[Program] = field(default_factory=list)
    variables: Dict[str, Variable] = field(default_factory=dict)
    copybooks: Dict[str, Copybook] = field(default_factory=dict)
    metrics: Metrics = field(default_factory=Metrics)
    analysis_timestamp: datetime = field(default_factory=datetime.now)
    config_hash: Optional[str] = None
    
    def get_program_by_id(self, program_id: str) -> Optional[Program]:
        """Get a program by its ID."""
        for program in self.programs:
            if program.program_id == program_id:
                return program
        return None
    
    def get_programs_with_copybooks(self) -> List[Program]:
        """Get all programs that use copybooks."""
        return [p for p in self.programs if p.has_copybooks()]
    
    def get_most_complex_programs(self, limit: int = 5) -> List[Program]:
        """Get the most complex programs."""
        sorted_programs = sorted(
            self.programs, 
            key=lambda p: p.get_complexity_score(), 
            reverse=True
        )
        return sorted_programs[:limit]
    
    def calculate_global_metrics(self) -> None:
        """Recalculate global metrics from programs."""
        self.metrics.total_programs = len(self.programs)
        self.metrics.total_variables = len(self.variables)
        self.metrics.total_copybooks = len(self.copybooks)
        
        total_complexity = 0
        total_lines = 0
        
        for program in self.programs:
            total_complexity += program.get_complexity_score()
            # Estimate lines from line ranges
            for division in program.divisions:
                if division.line_end and division.line_start:
                    total_lines += division.line_end - division.line_start
        
        self.metrics.total_lines = total_lines
        if self.metrics.total_programs > 0:
            self.metrics.avg_complexity = total_complexity / self.metrics.total_programs


@dataclass
class CacheEntry:
    """Represents a cached LLM response."""
    key: str
    content: str
    model: str
    created_at: datetime
    expires_at: Optional[datetime] = None
    hit_count: int = 0
    last_accessed: Optional[datetime] = None
    
    def is_expired(self) -> bool:
        """Check if cache entry has expired."""
        if self.expires_at is None:
            return False
        return datetime.now() > self.expires_at
    
    def access(self) -> str:
        """Access the cache entry and update metadata."""
        self.hit_count += 1
        self.last_accessed = datetime.now()
        return self.content


@dataclass
class TemplateContext:
    """Context data for template rendering."""
    project_name: str
    programs: List[Program]
    variables: Dict[str, Variable]
    metrics: Metrics
    generation_timestamp: datetime = field(default_factory=datetime.now)
    custom_data: Dict[str, any] = field(default_factory=dict)
    
    def get_program_count(self) -> int:
        """Get number of programs."""
        return len(self.programs)
    
    def get_total_complexity(self) -> int:
        """Get total complexity across all programs."""
        return sum(p.get_complexity_score() for p in self.programs)
