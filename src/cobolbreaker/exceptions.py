"""
Custom exceptions for CobolBreaker.

Defines specific exception types for different error scenarios
to enable better error handling and user feedback.
"""


class CobolBreakerError(Exception):
    """Base exception for all CobolBreaker errors."""
    
    def __init__(self, message: str, details: dict = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}
    
    def __str__(self) -> str:
        if self.details:
            return f"{self.message} (Details: {self.details})"
        return self.message


class ConfigurationError(CobolBreakerError):
    """Raised for configuration-related errors."""
    pass


class ParseError(CobolBreakerError):
    """Raised for COBOL parsing errors."""
    
    def __init__(self, message: str, file_path: str = None, line_number: int = None, 
                 column: int = None, details: dict = None):
        super().__init__(message, details)
        self.file_path = file_path
        self.line_number = line_number
        self.column = column
    
    def __str__(self) -> str:
        parts = [self.message]
        if self.file_path:
            parts.append(f"File: {self.file_path}")
        if self.line_number:
            parts.append(f"Line: {self.line_number}")
        if self.column:
            parts.append(f"Column: {self.column}")
        return " | ".join(parts)


class PreprocessorError(CobolBreakerError):
    """Raised for preprocessing errors."""
    pass


class CopybookError(PreprocessorError):
    """Raised for copybook-related errors."""
    
    def __init__(self, message: str, copybook_name: str = None, 
                 search_paths: list = None, details: dict = None):
        super().__init__(message, details)
        self.copybook_name = copybook_name
        self.search_paths = search_paths or []


class GraphError(CobolBreakerError):
    """Raised for graph construction and analysis errors."""
    pass


class LLMError(CobolBreakerError):
    """Raised for LLM integration errors."""
    
    def __init__(self, message: str, provider: str = None, model: str = None,
                 retry_count: int = None, details: dict = None):
        super().__init__(message, details)
        self.provider = provider
        self.model = model
        self.retry_count = retry_count


class CacheError(CobolBreakerError):
    """Raised for cache-related errors."""
    pass


class GenerationError(CobolBreakerError):
    """Raised for code/documentation generation errors."""
    
    def __init__(self, message: str, generator_type: str = None, 
                 template_name: str = None, details: dict = None):
        super().__init__(message, details)
        self.generator_type = generator_type
        self.template_name = template_name


class TemplateError(GenerationError):
    """Raised for template rendering errors."""
    
    def __init__(self, message: str, template_name: str = None, 
                 template_path: str = None, details: dict = None):
        super().__init__(message, "template", template_name, details)
        self.template_path = template_path


class ValidationError(CobolBreakerError):
    """Raised for validation errors."""
    pass


class FileError(CobolBreakerError):
    """Raised for file operation errors."""
    
    def __init__(self, message: str, file_path: str = None, operation: str = None,
                 details: dict = None):
        super().__init__(message, details)
        self.file_path = file_path
        self.operation = operation


class PerformanceError(CobolBreakerError):
    """Raised for performance-related issues."""
    
    def __init__(self, message: str, operation: str = None, 
                 duration: float = None, details: dict = None):
        super().__init__(message, details)
        self.operation = operation
        self.duration = duration


class AuthenticationError(LLMError):
    """Raised for authentication failures with LLM providers."""
    pass


class RateLimitError(LLMError):
    """Raised when rate limits are exceeded."""
    
    def __init__(self, message: str, retry_after: int = None, 
                 limit_type: str = None, details: dict = None):
        super().__init__(message, details=details)
        self.retry_after = retry_after
        self.limit_type = limit_type


class TimeoutError(LLMError):
    """Raised when operations timeout."""
    
    def __init__(self, message: str, timeout_seconds: int = None, 
                 operation: str = None, details: dict = None):
        super().__init__(message, details=details)
        self.timeout_seconds = timeout_seconds
        self.operation = operation


class DependencyError(CobolBreakerError):
    """Raised when required dependencies are missing."""
    
    def __init__(self, message: str, missing_dependency: str = None,
                 installation_hint: str = None, details: dict = None):
        super().__init__(message, details)
        self.missing_dependency = missing_dependency
        self.installation_hint = installation_hint
