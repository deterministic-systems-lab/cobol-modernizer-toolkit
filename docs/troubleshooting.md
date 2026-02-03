# Troubleshooting Guide

This guide helps you diagnose and resolve common issues with CobolBreaker.

## Installation Issues

### Python Version Compatibility

**Problem**: `Python 3.10+ required` error

**Solution**:
```bash
# Check Python version
python --version

# If using Python 2.x or < 3.10
# Install Python 3.10+ from https://python.org
# Or use pyenv
pyenv install 3.10.8
pyenv local 3.10.8
```

### Dependency Installation Failures

**Problem**: `pip install -r requirements.txt` fails

**Common Causes and Solutions**:

1. **Outdated pip**:
```bash
pip install --upgrade pip
```

2. **Missing system dependencies**:
```bash
# On Ubuntu/Debian
sudo apt-get install python3-dev build-essential

# On macOS
xcode-select --install

# On Windows
# Install Microsoft C++ Build Tools
```

3. **Permission errors**:
```bash
# Use virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### ANTLR4 Runtime Issues

**Problem**: `antlr4-python3-runtime` import errors

**Solution**:
```bash
# Reinstall ANTLR4 runtime
pip uninstall antlr4-python3-runtime
pip install antlr4-python3-runtime==4.11.1

# Verify installation
python -c "import antlr4; print('ANTLR4 OK')"
```

## Configuration Issues

### Invalid Configuration File

**Problem**: `Configuration validation failed`

**Debug Steps**:
```bash
# Validate configuration
python -m cobolbreaker validate --config config.yaml

# Check YAML syntax
python -c "import yaml; yaml.safe_load(open('config.yaml'))"
```

**Common YAML Errors**:
- Incorrect indentation (use spaces, not tabs)
- Missing colons after keys
- Unquoted special characters

### Missing Environment Variables

**Problem**: `API key not found` or similar errors

**Solution**:
```bash
# Set environment variables
export OPENAI_API_KEY="your-key-here"
export AZURE_OPENAI_API_KEY="your-key-here"

# Or create .env file
echo "OPENAI_API_KEY=your-key-here" > .env
echo "AZURE_OPENAI_API_KEY=your-key-here" >> .env

# Load .env file
python -c "from dotenv import load_dotenv; load_dotenv()"
```

### File Path Issues

**Problem**: `Source directory not found` or `Permission denied`

**Solutions**:
```bash
# Check directory exists
ls -la ./src

# Check permissions
chmod -R 755 ./src

# Use absolute paths
# In config.yaml:
# source_dir: "/full/path/to/src"
```

## Parsing Issues

### COBOL Syntax Errors

**Problem**: `Unable to parse file at line X`

**Debug Steps**:
```bash
# Enable debug mode
python -m cobolbreaker analyze --config config.yaml --debug

# Check specific file
python -m cobolbreaker parse --file problematic.cbl --verbose
```

**Common Causes and Solutions**:

1. **Incorrect COBOL dialect**:
```yaml
# In config.yaml, try different dialects
parser:
  dialect: "IBM"      # or "MF", "Gnu", "ACU"
```

2. **Column formatting issues**:
```yaml
parser:
  remove_columns: [1, 6]  # Remove sequence numbers
  tab_width: 4            # Set correct tab width
```

3. **Copybook not found**:
```yaml
parser:
  copybook_search_paths:
    - "./copybooks"
    - "./include"
    - "/usr/local/share/cobol/copybooks"
```

### Copybook Resolution Failures

**Problem**: `Copybook not found: BOOKNAME.cpy`

**Solutions**:
```bash
# Find copybook files
find . -name "*.cpy" -type f

# Check copybook search paths
grep -r "COPY" ./src --include="*.cbl"

# Manually specify copybook directory
parser:
  copybook_search_paths:
    - "./legacy/copybooks"
    - "./shared/include"
```

### Nested Copybook Issues

**Problem**: `Circular copybook dependency detected`

**Debug Steps**:
```bash
# Check copybook dependencies
python -m cobolbreaker analyze-copybooks --src ./src --graph

# Manually inspect copybooks
grep -h "COPY" ./copybooks/*.cpy | sort | uniq -c
```

## LLM Integration Issues

### API Key Problems

**Problem**: `Invalid API key` or `Authentication failed`

**Solutions**:
```bash
# Test API key manually
curl -H "Authorization: Bearer $OPENAI_API_KEY" \
     https://api.openai.com/v1/models

# Check environment variable
echo $OPENAI_API_KEY

# Verify in config
python -c "import os; print(os.getenv('OPENAI_API_KEY'))"
```

### Rate Limiting

**Problem**: `Rate limit exceeded` or `Too many requests`

**Solutions**:
```yaml
# Reduce request rate
llm:
  rate_limit: 30          # Requests per minute
  batch_size: 3           # Smaller batches
  retry_delay: 5.0        # Longer delays
  retry_attempts: 2      # Fewer retries
```

### Timeout Issues

**Problem**: `Request timeout after 30 seconds`

**Solutions**:
```yaml
llm:
  timeout: 60              # Increase timeout
  max_tokens: 500         # Reduce response size
  temperature: 0.1        # Lower temperature for faster responses
```

### Cache Issues

**Problem**: `Cache database locked` or `Cache corruption`

**Solutions**:
```bash
# Clear cache
python -m cobolbreaker cache --clear

# Rebuild cache
python -m cobolbreaker cache --rebuild

# Check cache integrity
python -m cobolbreaker cache --check
```

## Performance Issues

### Slow Processing

**Problem**: Analysis takes too long

**Optimization Steps**:

1. **Enable caching**:
```yaml
llm:
  cache_enabled: true
  cache_ttl: 168        # 1 week
```

2. **Parallel processing**:
```bash
# Use multiple cores
python -m cobolbreaker analyze --config config.yaml --parallel 4
```

3. **Process specific files**:
```bash
# Process only changed files
python -m cobolbreaker analyze --config config.yaml --files MAINPROG.cbl,UTIL1.cbl
```

### Memory Issues

**Problem**: `Memory allocation failed` or system becomes unresponsive

**Solutions**:
```bash
# Reduce parallel processing
python -m cobolbreaker analyze --config config.yaml --parallel 1

# Process files in batches
python -m cobolbreaker analyze --config config.yaml --batch-size 10

# Monitor memory usage
python -m cobolbreaker analyze --config config.yaml --monitor-memory
```

### Disk Space Issues

**Problem**: `No space left on device`

**Solutions**:
```bash
# Clean cache
python -m cobolbreaker cache --clear

# Clean temporary files
python -m cobolbreaker cleanup --temp

# Reduce output size
documentation:
  include_diagrams: false
  include_metrics: false
```

## Output Generation Issues

### Documentation Generation Failures

**Problem**: `MkDocs build failed`

**Debug Steps**:
```bash
# Check MkDocs installation
mkdocs --version

# Build documentation manually
cd output/documentation
mkdocs build --verbose

# Check for missing files
ls -la docs/
```

**Common Solutions**:
```bash
# Reinstall MkDocs
pip uninstall mkdocs
pip install mkdocs==1.5.2
pip install mkdocs-material==9.1.21

# Check theme installation
pip install mkdocs-material
```

### Scaffolding Compilation Errors

**Problem**: Generated Java/Python code doesn't compile

**Debug Steps**:
```bash
# Check Java compilation
cd output/java
mvn compile

# Check Python syntax
cd output/python
python -m py_compile src/*.py
```

**Common Issues and Solutions**:

1. **Invalid identifiers**:
```yaml
scaffolding:
  naming_convention:
    class_case: "PascalCase"
    method_case: "camelCase"
    variable_case: "camelCase"
```

2. **Type mapping errors**:
```yaml
scaffolding:
  type_mapping:
    "PIC CUSTOM": "String"    # Add custom mappings
```

### Empty Output Files

**Problem**: Generated files are empty or incomplete

**Debug Steps**:
```bash
# Check analysis results
python -m cobolbreaker analyze --config config.yaml --dry-run

# Verify template paths
ls -la templates/

# Check template syntax
python -c "from jinja2 import Environment; Environment()"
```

## Platform-Specific Issues

### Windows Issues

**Problem**: Path separator errors or command not found

**Solutions**:
```yaml
# Use forward slashes in config
project:
  source_dir: "./src"
  output_dir: "./output"

# Or use raw strings
project:
  source_dir: "C:\\cobol\\src"
  output_dir: "C:\\cobol\\output"
```

### macOS Issues

**Problem**: Permission denied or file not found

**Solutions**:
```bash
# Give terminal permissions
# System Preferences > Security & Privacy > Privacy > Full Disk Access

# Use Homebrew Python
brew install python@3.10
```

### Linux Issues

**Problem**: Missing system libraries

**Solutions**:
```bash
# Ubuntu/Debian
sudo apt-get install python3-dev build-essential libsqlite3-dev

# CentOS/RHEL
sudo yum install python3-devel gcc sqlite-devel
```

## Debug Mode

### Enabling Debug Logging

```bash
# Enable debug mode
python -m cobolbreaker analyze --config config.yaml --debug

# Set log level
python -m cobolbreaker analyze --config config.yaml --log-level DEBUG

# Save debug logs
python -m cobolbreaker analyze --config config.yaml --debug --log-file debug.log
```

### Analyzing Debug Output

**Key sections to check**:

1. **Configuration loading**:
```
DEBUG: Loading configuration from config.yaml
DEBUG: Project: Banking System
DEBUG: Parser dialect: IBM
```

2. **File discovery**:
```
DEBUG: Found 15 COBOL files in ./src
DEBUG: Found 8 copybooks in ./copybooks
```

3. **Parsing progress**:
```
DEBUG: Parsing MAINPROG.cbl...
DEBUG: Parse completed in 0.23s
DEBUG: AST nodes: 156
```

4. **LLM API calls**:
```
DEBUG: LLM request: paragraph MAIN-PARAGRAPH
DEBUG: Response received: 245 tokens
DEBUG: Cache hit: True
```

## Getting Help

### Collect Diagnostic Information

```bash
# Generate diagnostic report
python -m cobolbreaker diagnose --config config.yaml --output diagnostic.json

# System information
python -m cobolbreaker info

# Version information
python -m cobolbreaker --version
```

### Creating Bug Reports

When reporting issues, include:

1. **Configuration file** (remove sensitive data)
2. **Error messages** (full stack trace)
3. **Sample COBOL code** that reproduces the issue
4. **System information**:
```bash
python -m cobolbreaker info
```

5. **Debug logs**:
```bash
python -m cobolbreaker analyze --config config.yaml --debug > debug.log 2>&1
```

### Community Support

- **GitHub Issues**: Report bugs and request features
- **GitHub Discussions**: Ask questions and share experiences
- **Documentation**: Check latest docs at https://cobolbreaker.readthedocs.io

### Enterprise Support

For enterprise support:
- Email: cobolbreaker@deterministic-systems-lab.org
- Include diagnostic report and detailed issue description
- Response time: 24-48 hours

## Recovery Procedures

### Recovering from Failed Analysis

```bash
# Check partial results
ls -la output/

# Resume from last checkpoint
python -m cobolbreaker analyze --config config.yaml --resume

# Process only failed files
python -m cobolbreaker analyze --config config.yaml --failed-only
```

### Restoring from Backup

```bash
# Restore configuration
cp config.yaml.backup config.yaml

# Restore cache
cp -r cache.backup/* cache/

# Restore output
cp -r output.backup/* output/
```

### Manual Recovery Steps

1. **Identify failure point** from logs
2. **Fix underlying issue** (configuration, file permissions, etc.)
3. **Clear corrupted cache** if needed
4. **Restart analysis** with debug mode
5. **Monitor progress** closely
6. **Verify output** before proceeding
