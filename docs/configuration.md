# Configuration Reference

This document provides a comprehensive reference for all CobolBreaker configuration options.

## Configuration File Structure

CobolBreaker uses YAML configuration files. The main configuration file is typically named `config.yaml` and contains the following sections:

```yaml
project:           # Project metadata and paths
parser:            # COBOL parsing settings
llm:               # LLM integration settings
scaffolding:       # Code generation options
documentation:     # Documentation generation settings
logging:           # Logging configuration
```

## Project Configuration

```yaml
project:
  name: string                    # Project display name
  description: string             # Optional project description
  source_dir: string              # Path to COBOL source files
  output_dir: string              # Output directory for artifacts
  cache_dir: string               # SQLite cache location (optional)
  temp_dir: string                # Temporary files directory (optional)
  include_patterns: list          # File patterns to include
  exclude_patterns: list          # File patterns to exclude
```

### Details

- **name**: Human-readable project name used in documentation
- **description**: Optional description for documentation headers
- **source_dir**: Root directory containing COBOL files (.cbl, .cpy)
- **output_dir**: Directory where generated artifacts are saved
- **cache_dir**: Directory for SQLite cache (defaults to `./cache`)
- **temp_dir**: Temporary files location (defaults to system temp)
- **include_patterns**: Glob patterns for files to process (default: `["**/*.cbl", "**/*.cpy"]`)
- **exclude_patterns**: Glob patterns for files to ignore (default: `["**/test/**", "**/backup/**"]`)

### Example

```yaml
project:
  name: "Banking Core System"
  description: "Core banking and transaction processing system"
  source_dir: "./legacy/banking"
  output_dir: "./modernized/banking"
  cache_dir: "./cache/banking"
  include_patterns: ["**/*.cbl", "**/*.cpy"]
  exclude_patterns: ["**/test/**", "**/deprecated/**"]
```

## Parser Configuration

```yaml
parser:
  dialect: string                 # COBOL dialect
  remove_columns: list            # Columns to remove from parsing
  tab_width: integer             # Tab character width
  strict_mode: boolean           # Enable strict parsing
  max_errors: integer             # Maximum errors before abort
  encoding: string                # File encoding
  newline_handling: string        # Newline character handling
  copybook_search_paths: list     # Additional copybook directories
  preprocessor_directives: map    # Custom preprocessor settings
```

### COBOL Dialects

- **IBM**: IBM Enterprise COBOL (default)
- **MF**: MicroFocus COBOL
- **Gnu**: GnuCOBOL
- **ACU**: ACUCOBOL-GT

### Column Removal

COBOL often uses fixed-width formatting:
- **Columns 1-6**: Sequence numbers
- **Column 7**: Indicator (continuation, comment)
- **Columns 8-11**: Area A (division/section names)
- **Columns 12-72**: Area B (procedure code)
- **Columns 73-80**: Comments/identification

### Example

```yaml
parser:
  dialect: "IBM"
  remove_columns: [1, 6, 73, 80]
  tab_width: 4
  strict_mode: false
  max_errors: 100
  encoding: "cp037"
  newline_handling: "preserve"
  copybook_search_paths: 
    - "./copybooks"
    - "./shared/include"
  preprocessor_directives:
    replace_literals: true
    normalize_case: false
```

## LLM Configuration

```yaml
llm:
  provider: string                # LLM provider
  model: string                   # Model name
  api_key: string                 # API key or environment variable
  api_base: string                # Custom API endpoint
  temperature: number             # Response randomness (0.0-1.0)
  max_tokens: integer             # Maximum response tokens
  timeout: integer                # Request timeout (seconds)
  retry_attempts: integer         # Number of retry attempts
  retry_delay: number             # Delay between retries (seconds)
  cache_enabled: boolean          # Enable response caching
  cache_ttl: integer              # Cache time-to-live (hours)
  batch_size: integer             # Paragraphs per API call
  rate_limit: integer             # Requests per minute
```

### Providers

#### OpenAI
```yaml
llm:
  provider: "openai"
  model: "gpt-4-turbo"
  api_key: "${OPENAI_API_KEY}"
  api_base: "https://api.openai.com/v1"
```

#### Azure OpenAI
```yaml
llm:
  provider: "azure"
  model: "gpt-4"
  api_key: "${AZURE_OPENAI_API_KEY}"
  api_base: "https://your-resource.openai.azure.com/"
  api_version: "2023-12-01-preview"
```

### Example

```yaml
llm:
  provider: "openai"
  model: "gpt-4-turbo"
  api_key: "${OPENAI_API_KEY}"
  temperature: 0.1
  max_tokens: 1000
  timeout: 30
  retry_attempts: 3
  retry_delay: 2.0
  cache_enabled: true
  cache_ttl: 168  # 1 week
  batch_size: 5
  rate_limit: 60
```

## Scaffolding Configuration

```yaml
scaffolding:
  target_language: string         # Target language
  package_name: string            # Package/namespace
  class_prefix: string            # Prefix for generated classes
  class_suffix: string            # Suffix for generated classes
  generate_tests: boolean         # Generate unit test stubs
  include_comments: boolean       # Include LLM-generated comments
  include_annotations: boolean    # Include framework annotations
  type_mapping: map               # Custom type mappings
  naming_convention: map          # Naming style preferences
  template_overrides: map         # Custom template paths
```

### Target Languages

- **java**: Generate Java classes with Maven/Gradle build files
- **python**: Generate Python modules with setup.py/requirements.txt

### Type Mapping

Default COBOL to target language type mappings:

#### Java
```yaml
type_mapping:
  "PIC X": "String"
  "PIC X(n)": "String"
  "PIC 9": "Integer"
  "PIC 9(n)": "Long"
  "PIC S9": "Integer"
  "PIC S9(n)": "Long"
  "PIC 9(n)V9(n)": "BigDecimal"
  "PIC S9(n)V9(n)": "BigDecimal"
  "COMP-3": "BigDecimal"
  "COMP": "Integer"
```

#### Python
```yaml
type_mapping:
  "PIC X": "str"
  "PIC X(n)": "str"
  "PIC 9": "int"
  "PIC 9(n)": "int"
  "PIC S9": "int"
  "PIC S9(n)": "int"
  "PIC 9(n)V9(n)": "Decimal"
  "PIC S9(n)V9(n)": "Decimal"
  "COMP-3": "Decimal"
  "COMP": "int"
```

### Example

```yaml
scaffolding:
  target_language: "java"
  package_name: "com.bank.legacy.core"
  class_prefix: "Legacy"
  class_suffix: "Service"
  generate_tests: true
  include_comments: true
  include_annotations: true
  type_mapping:
    "PIC X(10)": "String"
    "PIC 9(5)": "Integer"
    "PIC 9(9)V99": "BigDecimal"
  naming_convention:
    class_case: "PascalCase"
    method_case: "camelCase"
    variable_case: "camelCase"
    constant_case: "UPPER_CASE"
  template_overrides:
    class_template: "./templates/java/CustomClass.java.j2"
    method_template: "./templates/java/CustomMethod.java.j2"
```

## Documentation Configuration

```yaml
documentation:
  title: string                   # Documentation site title
  description: string             # Site description
  author: string                  # Author name
  theme: string                   # MkDocs theme
  theme_options: map              # Theme customization
  plugins: list                   # MkDocs plugins
  markdown_extensions: list        # Markdown extensions
  navigation: list                # Site navigation structure
  include_diagrams: boolean       # Include flow diagrams
  diagram_format: string           # Diagram format (mermaid, plantuml)
  include_metrics: boolean        # Include analysis metrics
  include_cross_references: boolean # Include cross-references
```

### Example

```yaml
documentation:
  title: "Banking System Documentation"
  description: "Generated documentation for legacy banking system"
  author: "Modernization Team"
  theme: "material"
  theme_options:
    palette:
      primary: "blue"
      accent: "light-blue"
    font:
      text: "Roboto"
      code: "Roboto Mono"
  plugins:
    - "search"
    - "mermaid2"
  markdown_extensions:
    - "codehilite"
    - "admonition"
    - "toc"
  navigation:
    - "Overview": "index.md"
    - "Programs": "programs/"
    - "Data Dictionary": "data-dictionary.md"
    - "Analysis": "analysis.md"
  include_diagrams: true
  diagram_format: "mermaid"
  include_metrics: true
  include_cross_references: true
```

## Logging Configuration

```yaml
logging:
  level: string                   # Log level
  format: string                  # Log format
  file: string                    # Log file path
  max_size: string                # Maximum log file size
  backup_count: integer           # Number of backup files
  console_output: boolean         # Enable console logging
  structured_logging: boolean     # Enable JSON logging
  log_api_calls: boolean          # Log LLM API calls
  log_performance: boolean        # Performance metrics logging
```

### Log Levels

- **DEBUG**: Detailed debugging information
- **INFO**: General information messages
- **WARNING**: Warning messages
- **ERROR**: Error messages only
- **CRITICAL**: Critical errors only

### Example

```yaml
logging:
  level: "INFO"
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  file: "./logs/cobolbreaker.log"
  max_size: "10MB"
  backup_count: 5
  console_output: true
  structured_logging: false
  log_api_calls: true
  log_performance: true
```

## Environment Variables

CobolBreaker supports environment variable substitution in configuration files using the `${VARIABLE_NAME}` syntax:

```yaml
llm:
  api_key: "${OPENAI_API_KEY}"
  api_base: "${OPENAI_API_BASE}"

project:
  source_dir: "${COBOL_SOURCE_DIR}"
  output_dir: "${COBOL_OUTPUT_DIR}"
```

### Common Environment Variables

- **OPENAI_API_KEY**: OpenAI API key
- **AZURE_OPENAI_API_KEY**: Azure OpenAI API key
- **AZURE_OPENAI_ENDPOINT**: Azure OpenAI endpoint
- **COBOL_SOURCE_DIR**: Default source directory
- **COBOL_OUTPUT_DIR**: Default output directory
- **COBOL_LOG_LEVEL**: Default log level

## Configuration Validation

Validate your configuration file:

```bash
python -m cobolbreaker validate --config config.yaml
```

### Common Validation Errors

- **Missing required fields**: Essential configuration missing
- **Invalid file paths**: Source or output directories don't exist
- **Invalid type mappings**: Type mapping syntax errors
- **Invalid LLM settings**: API key missing or invalid model name

## Best Practices

1. **Use Environment Variables**: Never hardcode API keys or sensitive data
2. **Version Control**: Keep configuration files in version control
3. **Documentation**: Comment complex configuration sections
4. **Validation**: Always validate configuration before running analysis
5. **Backup**: Keep backup copies of working configurations
6. **Testing**: Test configurations with small code samples first

## Advanced Configuration

### Conditional Configuration

Use conditional logic based on environment:

```yaml
parser:
  dialect: "${COBOL_DIALECT:-IBM}"
  strict_mode: "${STRICT_MODE:-false}"

llm:
  provider: "${LLM_PROVIDER:-openai}"
  model: "${LLM_MODEL:-gpt-4-turbo}"
```

### Profile-Based Configuration

Create multiple configuration profiles:

```yaml
# config-dev.yaml
project:
  name: "Development Environment"
  source_dir: "./dev/src"
  output_dir: "./dev/output"

llm:
  temperature: 0.2
  max_tokens: 500

# config-prod.yaml
project:
  name: "Production Environment"
  source_dir: "./prod/src"
  output_dir: "./prod/output"

llm:
  temperature: 0.1
  max_tokens: 1000
```

### Configuration Inheritance

Use YAML anchors and aliases for shared configuration:

```yaml
base_config: &base
  parser:
    dialect: "IBM"
    remove_columns: [1, 6]

development:
  <<: *base
  project:
    name: "Dev Environment"
  llm:
    temperature: 0.2

production:
  <<: *base
  project:
    name: "Prod Environment"
  llm:
    temperature: 0.1
```
