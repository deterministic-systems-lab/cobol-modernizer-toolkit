#!/usr/bin/env python3
"""
CobolBreaker CLI Entry Point

Command-line interface for the CobolBreaker legacy modernization engine.
"""

import argparse
import logging
import sys
from pathlib import Path
from typing import Optional

from . import CobolBreaker, __version__
from .config import Configuration
from .exceptions import CobolBreakerError


def setup_logging(level: str = "INFO", log_file: Optional[str] = None) -> None:
    """Setup logging configuration."""
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    handlers = [logging.StreamHandler(sys.stdout)]
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file))
    
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format=log_format,
        handlers=handlers
    )


def create_parser() -> argparse.ArgumentParser:
    """Create command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="cobolbreaker",
        description="CobolBreaker: Legacy Modernization Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  cobolbreaker analyze --config config.yaml
  cobolbreaker docs --config config.yaml --output ./docs
  cobolbreaker scaffold --config config.yaml --language java
  cobolbreaker validate --config config.yaml
        """
    )
    
    parser.add_argument(
        "--version", 
        action="version", 
        version=f"CobolBreaker {__version__}"
    )
    
    parser.add_argument(
        "--config", 
        type=str, 
        default="config.yaml",
        help="Configuration file path (default: config.yaml)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    
    parser.add_argument(
        "--debug",
        action="store_true", 
        help="Enable debug logging"
    )
    
    parser.add_argument(
        "--log-file",
        type=str,
        help="Log file path"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Analyze command
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze COBOL codebase and generate all artifacts"
    )
    analyze_parser.add_argument(
        "--files",
        type=str,
        help="Comma-separated list of specific files to analyze"
    )
    analyze_parser.add_argument(
        "--parallel",
        type=int,
        default=1,
        help="Number of parallel processes"
    )
    analyze_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Perform analysis without generating output"
    )
    
    # Documentation command
    docs_parser = subparsers.add_parser(
        "docs",
        help="Generate documentation only"
    )
    docs_parser.add_argument(
        "--output",
        type=str,
        help="Output directory for documentation"
    )
    
    # Scaffolding command
    scaffold_parser = subparsers.add_parser(
        "scaffold", 
        help="Generate scaffolding code only"
    )
    scaffold_parser.add_argument(
        "--language",
        choices=["java", "python"],
        help="Target language for scaffolding"
    )
    scaffold_parser.add_argument(
        "--output",
        type=str,
        help="Output directory for scaffolding"
    )
    
    # Cache commands
    cache_parser = subparsers.add_parser(
        "cache",
        help="Cache management"
    )
    cache_parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear all cache"
    )
    cache_parser.add_argument(
        "--check",
        action="store_true",
        help="Check cache integrity"
    )
    cache_parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Rebuild cache from scratch"
    )
    
    # Validate command
    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate configuration and environment"
    )
    
    # Info command
    info_parser = subparsers.add_parser(
        "info",
        help="Display system information"
    )
    
    return parser


def handle_analyze(args, config: Configuration) -> int:
    """Handle analyze command."""
    try:
        breaker = CobolBreaker(config)
        
        if args.verbose:
            print(f"Analyzing COBOL codebase: {config.project.source_dir}")
        
        # Parse specific files if provided
        if args.files:
            file_list = [f.strip() for f in args.files.split(",")]
            result = breaker.analyze_files(file_list, parallel=args.parallel)
        else:
            result = breaker.analyze(parallel=args.parallel)
        
        if args.dry_run:
            print("Dry run completed successfully")
            print(f"Found {len(result.programs)} programs")
            print(f"Total lines: {result.metrics.total_lines}")
        else:
            # Generate all artifacts
            breaker.generate_documentation(result)
            breaker.generate_scaffolding(result)
            
            if args.verbose:
                print(f"Analysis complete. Results saved to {config.project.output_dir}")
        
        return 0
        
    except CobolBreakerError as e:
        print(f"Analysis failed: {e}", file=sys.stderr)
        return 1


def handle_docs(args, config: Configuration) -> int:
    """Handle docs command."""
    try:
        breaker = CobolBreaker(config)
        result = breaker.analyze()
        
        output_dir = args.output or config.project.output_dir
        breaker.generate_documentation(result, output_dir)
        
        print(f"Documentation generated in {output_dir}")
        return 0
        
    except CobolBreakerError as e:
        print(f"Documentation generation failed: {e}", file=sys.stderr)
        return 1


def handle_scaffold(args, config: Configuration) -> int:
    """Handle scaffold command."""
    try:
        breaker = CobolBreaker(config)
        result = breaker.analyze()
        
        # Override language if specified
        if args.language:
            config.scaffolding.target_language = args.language
        
        output_dir = args.output or config.project.output_dir
        breaker.generate_scaffolding(result, output_dir)
        
        print(f"Scaffolding generated in {output_dir}")
        return 0
        
    except CobolBreakerError as e:
        print(f"Scaffolding generation failed: {e}", file=sys.stderr)
        return 1


def handle_cache(args, config: Configuration) -> int:
    """Handle cache command."""
    try:
        from .llm.cache import LLMPromptCache
        
        cache = LLMPromptCache(config.llm)
        
        if args.clear:
            cache.clear()
            print("Cache cleared")
        elif args.check:
            integrity = cache.check_integrity()
            if integrity:
                print("Cache integrity: OK")
            else:
                print("Cache integrity: FAILED")
                return 1
        elif args.rebuild:
            cache.rebuild()
            print("Cache rebuilt")
        else:
            cache_info = cache.get_info()
            print(f"Cache entries: {cache_info['entries']}")
            print(f"Cache size: {cache_info['size_bytes']} bytes")
        
        return 0
        
    except CobolBreakerError as e:
        print(f"Cache operation failed: {e}", file=sys.stderr)
        return 1


def handle_validate(args, config: Configuration) -> int:
    """Handle validate command."""
    try:
        # Validate configuration
        config.validate()
        print("Configuration: VALID")
        
        # Validate source directory
        source_path = Path(config.project.source_dir)
        if not source_path.exists():
            print(f"Source directory not found: {source_path}")
            return 1
        print(f"Source directory: {source_path}")
        
        # Validate output directory
        output_path = Path(config.project.output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        print(f"Output directory: {output_path}")
        
        # Validate LLM configuration
        if config.llm.api_key:
            print("LLM API key: CONFIGURED")
        else:
            print("LLM API key: MISSING")
            return 1
        
        print("Environment: VALID")
        return 0
        
    except CobolBreakerError as e:
        print(f"Validation failed: {e}", file=sys.stderr)
        return 1


def handle_info(args) -> int:
    """Handle info command."""
    import platform
    import sys
    
    print("CobolBreaker System Information")
    print("=" * 40)
    print(f"Version: {__version__}")
    print(f"Python: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print(f"Architecture: {platform.architecture()[0]}")
    
    # Check dependencies
    try:
        import antlr4
        print(f"ANTLR4: {antlr4.__version__}")
    except ImportError:
        print("ANTLR4: NOT INSTALLED")
    
    try:
        import networkx
        print(f"NetworkX: {networkx.__version__}")
    except ImportError:
        print("NetworkX: NOT INSTALLED")
    
    try:
        import openai
        print(f"OpenAI: {openai.__version__}")
    except ImportError:
        print("OpenAI: NOT INSTALLED")
    
    try:
        import jinja2
        print(f"Jinja2: {jinja2.__version__}")
    except ImportError:
        print("Jinja2: NOT INSTALLED")
    
    return 0


def main() -> int:
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Setup logging
    if args.debug:
        log_level = "DEBUG"
    elif args.verbose:
        log_level = "INFO"
    else:
        log_level = "WARNING"
    
    setup_logging(log_level, args.log_file)
    
    # Handle commands that don't need configuration
    if args.command == "info":
        return handle_info(args)
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Load configuration
    try:
        config = Configuration.from_file(args.config)
    except Exception as e:
        print(f"Failed to load configuration: {e}", file=sys.stderr)
        return 1
    
    # Handle commands
    if args.command == "analyze":
        return handle_analyze(args, config)
    elif args.command == "docs":
        return handle_docs(args, config)
    elif args.command == "scaffold":
        return handle_scaffold(args, config)
    elif args.command == "cache":
        return handle_cache(args, config)
    elif args.command == "validate":
        return handle_validate(args, config)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
