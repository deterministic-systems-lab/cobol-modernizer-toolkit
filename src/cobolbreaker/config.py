"""
Configuration management for CobolBreaker.

Handles loading, validation, and management of configuration settings
from YAML files and environment variables.
"""

import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import yaml
from pydantic import BaseModel, Field, validator


class ProjectConfig(BaseModel):
    """Project configuration settings."""
    name: str
    description: Optional[str] = None
    source_dir: str
    output_dir: str
    cache_dir: Optional[str] = "./cache"
    temp_dir: Optional[str] = "./temp"
    include_patterns: List[str] = Field(default_factory=lambda: ["**/*.cbl", "**/*.cpy"])
    exclude_patterns: List[str] = Field(default_factory=lambda: ["**/test/**", "**/backup/**"])
    
    @validator('source_dir', 'output_dir', 'cache_dir', 'temp_dir')
    def resolve_paths(cls, v):
        """Resolve environment variables in paths."""
        if isinstance(v, str):
            # Replace ${VAR} with environment variable
            pattern = r'\$\{([^}]+)\}'
            def replace_var(match):
                var_name = match.group(1)
                return os.getenv(var_name, match.group(0))
            return re.sub(pattern, replace_var, v)
        return v


class ParserConfig(BaseModel):
    """Parser configuration settings."""
    dialect: str = Field(default="IBM", regex="^(IBM|MF|Gnu|ACU)$")
    remove_columns: List[int] = Field(default_factory=lambda: [1, 6])
    tab_width: int = Field(default=4, ge=1, le=8)
    strict_mode: bool = False
    max_errors: int = Field(default=100, ge=1)
    encoding: str = "utf-8"
    newline_handling: str = Field(default="preserve", regex="^(preserve|unix|windows)$")
    copybook_search_paths: List[str] = Field(default_factory=list)
    preprocessor_directives: Dict[str, Any] = Field(default_factory=dict)


class LLMConfig(BaseModel):
    """LLM integration configuration."""
    provider: str = Field(default="openai", regex="^(openai|azure)$")
    model: str = "gpt-4-turbo"
    api_key: str
    api_base: Optional[str] = None
    api_version: Optional[str] = None
    temperature: float = Field(default=0.1, ge=0.0, le=2.0)
    max_tokens: int = Field(default=1000, ge=1, le=4000)
    timeout: int = Field(default=30, ge=1)
    retry_attempts: int = Field(default=3, ge=0)
    retry_delay: float = Field(default=2.0, ge=0.0)
    cache_enabled: bool = True
    cache_ttl: int = Field(default=168, ge=1)  # hours
    batch_size: int = Field(default=5, ge=1, le=20)
    rate_limit: int = Field(default=60, ge=1)  # requests per minute
    
    @validator('api_key')
    def resolve_api_key(cls, v):
        """Resolve API key from environment variable if needed."""
        if v.startswith('${') and v.endswith('}'):
            var_name = v[2:-1]
            env_value = os.getenv(var_name)
            if not env_value:
                raise ValueError(f"Environment variable {var_name} not found")
            return env_value
        return v


class ScaffoldingConfig(BaseModel):
    """Code scaffolding configuration."""
    target_language: str = Field(default="java", regex="^(java|python)$")
    package_name: str = "com.company.legacy"
    class_prefix: str = ""
    class_suffix: str = "Service"
    generate_tests: bool = False
    include_comments: bool = True
    include_annotations: bool = True
    type_mapping: Dict[str, str] = Field(default_factory=dict)
    naming_convention: Dict[str, str] = Field(default_factory=lambda: {
        "class_case": "PascalCase",
        "method_case": "camelCase", 
        "variable_case": "camelCase",
        "constant_case": "UPPER_CASE"
    })
    template_overrides: Dict[str, str] = Field(default_factory=dict)


class DocumentationConfig(BaseModel):
    """Documentation generation configuration."""
    title: str = "COBOL System Documentation"
    description: str = "Generated documentation for legacy COBOL system"
    author: str = "Modernization Team"
    theme: str = "material"
    theme_options: Dict[str, Any] = Field(default_factory=lambda: {
        "palette": {"primary": "blue", "accent": "light-blue"},
        "font": {"text": "Roboto", "code": "Roboto Mono"}
    })
    plugins: List[str] = Field(default_factory=lambda: ["search", "mermaid2"])
    markdown_extensions: List[str] = Field(default_factory=lambda: [
        "codehilite", "admonition", "toc"
    ])
    navigation: List[Dict[str, str]] = Field(default_factory=lambda: [
        {"Overview": "index.md"},
        {"Programs": "programs/"},
        {"Data Dictionary": "data-dictionary.md"},
        {"Analysis": "analysis.md"}
    ])
    include_diagrams: bool = True
    diagram_format: str = Field(default="mermaid", regex="^(mermaid|plantuml)$")
    include_metrics: bool = True
    include_cross_references: bool = True


class LoggingConfig(BaseModel):
    """Logging configuration."""
    level: str = Field(default="INFO", regex="^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$")
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file: Optional[str] = "./logs/cobolbreaker.log"
    max_size: str = "10MB"
    backup_count: int = Field(default=5, ge=1)
    console_output: bool = True
    structured_logging: bool = False
    log_api_calls: bool = True
    log_performance: bool = True


class Configuration(BaseModel):
    """Main configuration container."""
    project: ProjectConfig
    parser: ParserConfig = Field(default_factory=ParserConfig)
    llm: LLMConfig
    scaffolding: ScaffoldingConfig = Field(default_factory=ScaffoldingConfig)
    documentation: DocumentationConfig = Field(default_factory=DocumentationConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    
    @classmethod
    def from_file(cls, config_path: Union[str, Path]) -> "Configuration":
        """Load configuration from YAML file."""
        config_path = Path(config_path)
        
        if not config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
        with open(config_path, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)
        
        return cls(**config_data)
    
    def to_file(self, config_path: Union[str, Path]) -> None:
        """Save configuration to YAML file."""
        config_path = Path(config_path)
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.dict(), f, default_flow_style=False, indent=2)
    
    def validate(self) -> None:
        """Validate configuration settings."""
        # Validate paths exist or can be created
        source_path = Path(self.project.source_dir)
        if not source_path.exists():
            raise ValueError(f"Source directory does not exist: {source_path}")
        
        # Validate LLM configuration
        if not self.llm.api_key:
            raise ValueError("LLM API key is required")
        
        # Validate parser dialect
        valid_dialects = ["IBM", "MF", "Gnu", "ACU"]
        if self.parser.dialect not in valid_dialects:
            raise ValueError(f"Invalid parser dialect: {self.parser.dialect}")
        
        # Validate scaffolding language
        valid_languages = ["java", "python"]
        if self.scaffolding.target_language not in valid_languages:
            raise ValueError(f"Invalid target language: {self.scaffolding.target_language}")
    
    def get_default_type_mapping(self) -> Dict[str, str]:
        """Get default type mappings for the target language."""
        if self.scaffolding.target_language == "java":
            return {
                "PIC X": "String",
                "PIC X(n)": "String",
                "PIC 9": "Integer",
                "PIC 9(n)": "Long",
                "PIC S9": "Integer",
                "PIC S9(n)": "Long",
                "PIC 9(n)V9(n)": "BigDecimal",
                "PIC S9(n)V9(n)": "BigDecimal",
                "COMP-3": "BigDecimal",
                "COMP": "Integer"
            }
        elif self.scaffolding.target_language == "python":
            return {
                "PIC X": "str",
                "PIC X(n)": "str",
                "PIC 9": "int",
                "PIC 9(n)": "int",
                "PIC S9": "int",
                "PIC S9(n)": "int",
                "PIC 9(n)V9(n)": "Decimal",
                "PIC S9(n)V9(n)": "Decimal",
                "COMP-3": "Decimal",
                "COMP": "int"
            }
        else:
            return {}
    
    def ensure_directories(self) -> None:
        """Ensure all required directories exist."""
        directories = [
            self.project.output_dir,
            self.project.cache_dir,
            self.project.temp_dir,
        ]
        
        if self.logging.file:
            directories.append(Path(self.logging.file).parent)
        
        for directory in directories:
            if directory:
                Path(directory).mkdir(parents=True, exist_ok=True)
