# Contributing to CobolBreaker

Thank you for your interest in contributing to CobolBreaker! This guide will help you get started with contributing to this open-source COBOL modernization project.

## Table of Contents

- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contribution Guidelines](#contribution-guidelines)
- [Code Style](#code-style)
- [Testing](#testing)
- [Documentation](#documentation)
- [Pull Request Process](#pull-request-process)
- [Community Guidelines](#community-guidelines)

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- Basic understanding of COBOL (helpful but not required)
- Familiarity with Python development

### First Steps

1. **Fork the Repository**
   ```bash
   # Fork the repository on GitHub
   # Clone your fork
   git clone https://github.com/your-username/cobol-modernizer-toolkit.git
   cd cobol-modernizer-toolkit
   ```

2. **Set Up Development Environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install development dependencies
   pip install -r requirements-dev.txt
   pip install -e .
   ```

3. **Verify Setup**
   ```bash
   # Run tests to ensure everything works
   python -m pytest
   
   # Check code formatting
   black --check .
   flake8 .
   ```

## Development Setup

### Project Structure

```
cobol-modernizer-toolkit/
├── src/
│   └── cobolbreaker/           # Main package
│       ├── core/               # Core parsing and analysis
│       ├── llm/                # LLM integration
│       ├── generators/         # Code generation
│       └── utils/              # Utilities
├── tests/                      # Test suite
├── docs/                       # Documentation
├── examples/                   # Example COBOL code
├── templates/                  # Jinja2 templates
├── grammars/                   # ANTLR4 grammars
└── requirements*.txt           # Dependencies
```

### Development Dependencies

Install development requirements:
```bash
pip install -r requirements-dev.txt
```

This includes:
- **pytest**: Testing framework
- **black**: Code formatting
- **flake8**: Linting
- **mypy**: Type checking
- **pre-commit**: Git hooks
- **sphinx**: Documentation generation

### Pre-commit Hooks

Set up pre-commit hooks:
```bash
pre-commit install
```

This will run automatically before each commit:
- Code formatting with black
- Linting with flake8
- Type checking with mypy
- Basic tests

## Contribution Guidelines

### Types of Contributions

We welcome the following types of contributions:

1. **Bug Fixes**: Fix issues in existing functionality
2. **New Features**: Add new capabilities
3. **Documentation**: Improve docs and examples
4. **Test Coverage**: Add tests for existing code
5. **Performance**: Optimize existing code
6. **COBOL Samples**: Provide real-world COBOL examples

### Finding Issues to Work On

1. **Good First Issues**: Look for issues labeled `good first issue`
2. **Help Wanted**: Issues labeled `help wanted` need community help
3. **Bugs**: Issues labeled `bug` need fixing
4. **Enhancements**: Issues labeled `enhancement` are feature requests

### Claiming Issues

To avoid duplicate work:
1. Comment on the issue you want to work on
2. Wait for maintainer assignment
3. Create a draft pull request early to signal your work

## Code Style

### Python Style Guidelines

We follow PEP 8 with some additional rules:

1. **Formatting**: Use black for automatic formatting
   ```bash
   black src/ tests/
   ```

2. **Line Length**: Maximum 88 characters (black default)

3. **Naming Conventions**:
   - Classes: `PascalCase`
   - Functions/Variables: `snake_case`
   - Constants: `UPPER_SNAKE_CASE`
   - Private members: `_leading_underscore`

4. **Type Hints**: Use type hints for all public APIs
   ```python
   def parse_file(file_path: str) -> ASTNode:
       """Parse a COBOL file and return AST."""
       pass
   ```

5. **Docstrings**: Use Google-style docstrings
   ```python
   def analyze_paragraph(paragraph: Paragraph) -> AnalysisResult:
       """Analyze a COBOL paragraph.
       
       Args:
           paragraph: The paragraph to analyze.
           
       Returns:
           AnalysisResult containing business rules and summary.
           
       Raises:
           ParseError: If paragraph cannot be parsed.
       """
       pass
   ```

### Import Organization

```python
# Standard library imports
import os
import sys
from typing import Dict, List, Optional

# Third-party imports
import antlr4
from networkx import DiGraph

# Local imports
from cobolbreaker.core.parser import CobolParser
from cobolbreaker.models import Paragraph
```

### Error Handling

Use specific exceptions and proper error handling:

```python
from cobolbreaker.exceptions import ParseError, ConfigurationError

def parse_file(file_path: str) -> ASTNode:
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return parse_content(content)
    except FileNotFoundError:
        raise ConfigurationError(f"File not found: {file_path}")
    except ParseError as e:
        raise ParseError(f"Failed to parse {file_path}: {e}")
```

## Testing

### Test Structure

```
tests/
├── unit/                       # Unit tests
│   ├── test_parser.py
│   ├── test_analyzer.py
│   └── test_generators.py
├── integration/                # Integration tests
│   ├── test_full_pipeline.py
│   └── test_real_cobol.py
├── fixtures/                   # Test data
│   ├── sample_cobol/
│   └── expected_outputs/
└── conftest.py                 # pytest configuration
```

### Writing Tests

1. **Unit Tests**: Test individual functions/classes
   ```python
   import pytest
   from cobolbreaker.core.parser import CobolParser
   
   def test_parse_simple_program():
       parser = CobolParser()
       ast = parser.parse_file("tests/fixtures/simple.cbl")
       assert ast.get_program_id() == "SIMPLE"
   ```

2. **Integration Tests**: Test full workflows
   ```python
   def test_full_analysis_pipeline():
       breaker = CobolBreaker("test_config.yaml")
       result = breaker.analyze()
       assert len(result.programs) > 0
       assert result.metrics.parsing_errors == 0
   ```

3. **Fixtures**: Use pytest fixtures for common setup
   ```python
   @pytest.fixture
   def sample_cobol_code():
       return """
           IDENTIFICATION DIVISION.
           PROGRAM-ID. SAMPLE.
           PROCEDURE DIVISION.
               MAIN-PARAGRAPH.
                   DISPLAY "Hello World".
                   STOP RUN.
       """
   ```

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/unit/test_parser.py

# Run with coverage
python -m pytest --cov=cobolbreaker --cov-report=html

# Run integration tests only
python -m pytest tests/integration/

# Run with verbose output
python -m pytest -v
```

### Test Coverage

We aim for >90% test coverage. Check coverage:
```bash
python -m pytest --cov=cobolbreaker --cov-report=term-missing
```

## Documentation

### Documentation Types

1. **API Documentation**: Auto-generated from docstrings
2. **User Documentation**: Guides and tutorials in `docs/`
3. **Code Comments**: Inline comments for complex logic
4. **Examples**: Working examples in `examples/`

### Writing Documentation

1. **Markdown Format**: Use GitHub-flavored markdown
2. **Code Examples**: Include working code samples
3. **Screenshots**: Add screenshots for UI components
4. **Links**: Use relative links for internal navigation

### Building Documentation

```bash
# Install documentation dependencies
pip install -r requirements-docs.txt

# Build documentation
cd docs/
make html

# Serve locally
python -m http.server 8000
# Visit http://localhost:8000
```

## Pull Request Process

### Before Submitting

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Write clean, well-documented code
   - Add tests for new functionality
   - Update documentation
   - Follow code style guidelines

3. **Test Your Changes**
   ```bash
   # Run full test suite
   python -m pytest
   
   # Check code style
   black --check .
   flake8 .
   mypy src/
   
   # Test with real COBOL samples
   python -m cobolbreaker analyze --config test-config.yaml
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```

### Pull Request Guidelines

1. **Use Conventional Commits**
   - `feat:` New features
   - `fix:` Bug fixes
   - `docs:` Documentation changes
   - `style:` Code style changes
   - `refactor:` Code refactoring
   - `test:` Test additions/changes
   - `chore:` Maintenance tasks

2. **Pull Request Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Breaking change
   
   ## Testing
   - [ ] Unit tests pass
   - [ ] Integration tests pass
   - [ ] Manual testing completed
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Documentation updated
   - [ ] Tests added/updated
   ```

3. **Pull Request Process**
   - Create pull request against `main` branch
   - Fill out the PR template completely
   - Wait for code review
   - Address feedback promptly
   - Maintain conversation in PR

### Code Review Process

1. **Reviewer Guidelines**:
   - Check code quality and style
   - Verify test coverage
   - Ensure documentation is updated
   - Validate functionality

2. **Author Response**:
   - Address all review comments
   - Explain design decisions
   - Update code as needed
   - Mark conversations as resolved

## Community Guidelines

### Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please:

- Be respectful and considerate
- Use inclusive language
- Focus on constructive feedback
- Help others learn and grow
- Report inappropriate behavior

### Communication Channels

1. **GitHub Issues**: Bug reports and feature requests
2. **GitHub Discussions**: General questions and ideas
3. **Pull Requests**: Code contributions and reviews
4. **Email**: Private matters at cobolbreaker@deterministic-systems-lab.org

### Getting Help

1. **Documentation**: Check docs first
2. **Issues**: Search existing issues
3. **Discussions**: Ask questions in GitHub Discussions
4. **Maintainers**: Tag maintainers for urgent issues

## Recognition

### Contributor Recognition

We recognize contributions through:

- **Contributor List**: Maintained in README
- **Release Notes**: Mention contributors in releases
- **Blog Posts**: Highlight significant contributions
- **Community Events**: Feature contributors in calls

### Becoming a Maintainer

Active contributors may be invited to become maintainers. Criteria:

- Consistent quality contributions
- Good understanding of codebase
- Helpful code reviews
- Community engagement
- Commitment to project goals

## Development Workflow

### Daily Development

1. **Sync with Main**
   ```bash
   git checkout main
   git pull upstream main
   ```

2. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature
   ```

3. **Development Loop**
   - Write code
   - Write tests
   - Run tests
   - Commit changes
   - Push to fork

4. **Pull Request**
   - Create PR when ready
   - Address feedback
   - Merge when approved

### Release Process

Maintainers follow this process for releases:

1. **Prepare Release**
   - Update version numbers
   - Update changelog
   - Tag release

2. **Test Release**
   - Run full test suite
   - Test installation
   - Verify documentation

3. **Publish Release**
   - Create GitHub release
   - Publish to PyPI
   - Update documentation

## Resources

### Development Tools

- **IDE**: VS Code, PyCharm, or similar
- **Git**: GitHub Desktop or command line
- **Testing**: pytest with plugins
- **Documentation**: Sphinx and MkDocs
- **Code Quality**: black, flake8, mypy

### Learning Resources

- **Python Documentation**: https://docs.python.org/
- **COBOL Reference**: IBM COBOL documentation
- **ANTLR4 Documentation**: https://www.antlr.org/
- **Jinja2 Templates**: https://jinja.palletsprojects.com/

### Project Resources

- **Project Roadmap**: Check GitHub Projects
- **Architecture Docs**: See `docs/architecture.md`
- **API Reference**: Auto-generated in `docs/api.md`
- **Examples**: See `examples/` directory

Thank you for contributing to CobolBreaker! Your contributions help make COBOL modernization accessible to everyone.
