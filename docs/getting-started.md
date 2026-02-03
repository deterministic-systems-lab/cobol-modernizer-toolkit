# Getting Started with CobolBreaker

This guide will help you get CobolBreaker up and running to analyze and modernize your COBOL codebase.

## Prerequisites

### System Requirements
- **Python**: 3.10 or higher
- **Operating System**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 18.04+)
- **Memory**: Minimum 4GB RAM, 8GB recommended for large codebases
- **Storage**: 1GB free space for installation and cache

### Optional Requirements
- **OpenAI API Key**: For LLM-powered semantic analysis
- **Git**: For cloning and version control
- **MkDocs**: For documentation generation (auto-installed)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/deterministic-systems-lab/cobol-modernizer-toolkit.git
cd cobol-modernizer-toolkit
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -m cobolbreaker --help
```

You should see the CobolBreaker CLI help message.

## Quick Start

### 1. Prepare Your COBOL Code

Organize your COBOL files in a directory structure:

```
my-cobol-project/
├── src/
│   ├── MAINPROG.cbl
│   ├── UTIL1.cbl
│   └── UTIL2.cbl
├── copybooks/
│   ├── COMMON.cpy
│   ├── RECORDS.cpy
│   └── CONSTANTS.cpy
└── include/
    └── MACROS.cpy
```

### 2. Create Configuration

Create a `config.yaml` file:

```yaml
project:
  name: "My COBOL Project"
  source_dir: "./my-cobol-project"
  output_dir: "./output"

parser:
  dialect: "IBM"
  remove_columns: [1, 6]
  tab_width: 4

llm:
  provider: "openai"
  model: "gpt-4-turbo"
  temperature: 0.1
  max_tokens: 1000
  api_key: "${OPENAI_API_KEY}"  # Set as environment variable

scaffolding:
  target_language: "java"
  package_name: "com.mycompany.legacy"
```

### 3. Set Environment Variables

```bash
export OPENAI_API_KEY="your-api-key-here"
```

### 4. Run Analysis

```bash
python -m cobolbreaker analyze --config config.yaml
```

### 5. View Results

After completion, check the output directory:

```
output/
├── documentation/
│   ├── index.html
│   ├── programs/
│   │   ├── MAINPROG.html
│   │   ├── UTIL1.html
│   │   └── UTIL2.html
│   └── assets/
└── scaffolding/
    ├── java/
    │   ├── src/
    │   │   └── com/mycompany/legacy/
    │   │       ├── MainProg.java
    │   │       ├── Util1.java
    │   │       └── Util2.java
    │   └── pom.xml
    └── python/
        ├── src/
        │   ├── main_prog.py
        │   ├── util1.py
        │   └── util2.py
        └── requirements.txt
```

## Configuration Guide

### Project Settings

```yaml
project:
  name: "Project Name"           # Display name for documentation
  source_dir: "./input"          # Path to COBOL source files
  output_dir: "./output"         # Output directory for artifacts
  cache_dir: "./cache"           # SQLite cache location (optional)
```

### Parser Configuration

```yaml
parser:
  dialect: "IBM"                 # COBOL dialect: IBM, MF, Gnu
  remove_columns: [1, 6]         # Columns to remove (sequence numbers)
  tab_width: 4                   # Tab character width
  strict_mode: false             # Enable strict parsing
  max_errors: 100                # Maximum parsing errors before abort
```

### LLM Settings

```yaml
llm:
  provider: "openai"             # Provider: openai, azure
  model: "gpt-4-turbo"           # Model name
  temperature: 0.1               # Response randomness (0.0-1.0)
  max_tokens: 1000              # Maximum response length
  timeout: 30                    # Request timeout in seconds
  retry_attempts: 3              # Number of retry attempts
  cache_enabled: true            # Enable response caching
```

### Scaffolding Options

```yaml
scaffolding:
  target_language: "java"        # Target: java, python
  package_name: "com.company.legacy"
  class_prefix: ""              # Prefix for generated classes
  generate_tests: false         # Generate unit test stubs
  include_comments: true         # Include LLM-generated comments
```

## Command Line Interface

### Basic Commands

```bash
# Analyze COBOL codebase
python -m cobolbreaker analyze --config config.yaml

# Generate documentation only
python -m cobolbreaker docs --config config.yaml

# Generate scaffolding only
python -m cobolbreaker scaffold --config config.yaml

# Clear cache
python -m cobolbreaker cache --clear

# Show version
python -m cobolbreaker --version
```

### Advanced Options

```bash
# Verbose output
python -m cobolbreaker analyze --config config.yaml --verbose

# Specific files only
python -m cobolbreaker analyze --config config.yaml --files MAINPROG.cbl,UTIL1.cbl

# Parallel processing
python -m cobolbreaker analyze --config config.yaml --parallel 4

# Dry run (no output generation)
python -m cobolbreaker analyze --config config.yaml --dry-run
```

## Supported COBOL Features

### Data Division
- PIC clauses (X, 9, S, V, P)
- REDEFINES and OCCURS
- 88-level condition names
- COMP, COMP-3, COMP-5 usage
- Group and elementary items

### Procedure Division
- PERFORM statements (inline, paragraph, section)
- GO TO statements (conditional, unconditional)
- IF/ELSE/END-IF constructs
- EVALUATE statements
- CALL statements and LINKAGE SECTION
- File operations (READ, WRITE, REWRITE, DELETE)

### Copybook Support
- Nested copybooks
- Conditional compilation (COPY...REPLACING)
- Parameter passing
- Library management

## Troubleshooting

### Common Issues

**Parsing Errors**
```
Error: Unable to parse file MAINPROG.cbl at line 45
```
- Check COBOL dialect setting in config
- Verify copybook paths and dependencies
- Ensure proper column formatting

**LLM API Errors**
```
Error: OpenAI API rate limit exceeded
```
- Check API key and quota
- Reduce parallel processing
- Enable caching to minimize API calls

**Memory Issues**
```
Error: Memory allocation failed
```
- Reduce parallel processing count
- Process files in smaller batches
- Increase system RAM

### Debug Mode

Enable debug logging:

```bash
python -m cobolbreaker analyze --config config.yaml --debug
```

This creates detailed logs in `logs/cobolbreaker.log`.

### Validation

Validate your configuration:

```bash
python -m cobolbreaker validate --config config.yaml
```

## Next Steps

1. **Explore Generated Documentation**: Open `output/documentation/index.html` in your browser
2. **Review Scaffolding**: Examine the generated Java/Python code structure
3. **Customize Templates**: Modify Jinja2 templates in `templates/` directory
4. **Extend Functionality**: Write custom generators or analyzers
5. **Contribute**: See [Contributing Guide](contributing.md) for development setup

## Examples

### Banking System Example

```yaml
project:
  name: "Core Banking System"
  source_dir: "./examples/banking"
  output_dir: "./output/banking"

parser:
  dialect: "IBM"
  remove_columns: [1, 6]

llm:
  provider: "openai"
  model: "gpt-4-turbo"
  temperature: 0.1

scaffolding:
  target_language: "java"
  package_name: "com.bank.core"
```

### Insurance System Example

```yaml
project:
  name: "Insurance Claims Processing"
  source_dir: "./examples/insurance"
  output_dir: "./output/insurance"

parser:
  dialect: "MicroFocus"
  remove_columns: [1, 6]

llm:
  provider: "azure"
  model: "gpt-4"
  temperature: 0.2

scaffolding:
  target_language: "python"
  package_name: "insurance.claims"
```

## Additional Resources

- [Configuration Reference](configuration.md)
- [Template Customization](templates.md)
- [API Documentation](api.md)
- [Examples Repository](https://github.com/deterministic-systems-lab/cobolbreaker-examples)
- [Community Forum](https://github.com/deterministic-systems-lab/cobol-modernizer-toolkit/discussions)

## Support

If you encounter issues or have questions:

1. Check the [Troubleshooting Guide](troubleshooting.md)
2. Search [GitHub Issues](https://github.com/deterministic-systems-lab/cobol-modernizer-toolkit/issues)
3. Start a [Discussion](https://github.com/deterministic-systems-lab/cobol-modernizer-toolkit/discussions)
4. Review [Documentation](https://cobolbreaker.readthedocs.io)

For enterprise support or custom development, contact the maintainers at cobolbreaker@deterministic-systems-lab.org.
