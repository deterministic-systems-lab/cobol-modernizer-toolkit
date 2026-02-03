# API Documentation

This document describes the CobolBreaker Python API for programmatic integration and custom development.

## Core API

### Main Entry Point

```python
from cobolbreaker import CobolBreaker

# Initialize CobolBreaker
breaker = CobolBreaker(config_path="config.yaml")

# Analyze COBOL codebase
result = breaker.analyze()

# Generate documentation
breaker.generate_documentation(result)

# Generate scaffolding
breaker.generate_scaffolding(result)
```

### Configuration Class

```python
from cobolbreaker.config import Configuration

# Load configuration
config = Configuration.from_file("config.yaml")

# Or create programmatically
config = Configuration(
    project=ProjectConfig(
        name="My Project",
        source_dir="./src",
        output_dir="./output"
    ),
    parser=ParserConfig(
        dialect="IBM",
        remove_columns=[1, 6]
    ),
    llm=LLMConfig(
        provider="openai",
        model="gpt-4-turbo",
        api_key="your-api-key"
    )
)
```

## Parser API

### Preprocessor

```python
from cobolbreaker.core.preprocessor import Preprocessor

preprocessor = Preprocessor(config.parser)

# Process single file
processed_code = preprocessor.process_file("program.cbl")

# Process directory
processed_files = preprocessor.process_directory("./src")

# Inject copybooks
code_with_copybooks = preprocessor.inject_copybooks(
    code, 
    search_paths=["./copybooks"]
)
```

### Parser

```python
from cobolbreaker.core.parser import CobolParser

parser = CobolParser(config.parser)

# Parse single file
ast = parser.parse_file("program.cbl")

# Parse multiple files
asts = parser.parse_directory("./src")

# Extract variables
variables = parser.extract_variables(ast)

# Extract paragraphs
paragraphs = parser.extract_paragraphs(ast)
```

### AST Navigation

```python
from cobolbreaker.core.ast import ASTNode

# Navigate AST
root = ast.get_root()
divisions = root.find_children("division")

# Find specific nodes
data_division = root.find_first("division", name="DATA DIVISION")
procedure_division = root.find_first("division", name="PROCEDURE DIVISION")

# Get node information
node_type = data_division.get_type()
node_text = data_division.get_text()
line_number = data_division.get_line_number()
```

## Graph API

### Control Flow Graph

```python
from cobolbreaker.core.graph import ControlFlowGraph

cfg = ControlFlowGraph()

# Build from AST
cfg.build_from_ast(ast)

# Add nodes manually
cfg.add_node("PARAGRAPH-A", type="paragraph", line_start=10)
cfg.add_node("PARAGRAPH-B", type="paragraph", line_start=25)

# Add edges
cfg.add_edge("PARAGRAPH-A", "PARAGRAPH-B", type="fall-through")
cfg.add_edge("PARAGRAPH-B", "PARAGRAPH-A", type="perform")

# Get graph information
nodes = cfg.get_nodes()
edges = cfg.get_edges()
cycles = cfg.find_cycles()

# Export to different formats
mermaid_code = cfg.to_mermaid()
dot_code = cfg.to_dot()
json_data = cfg.to_json()
```

### Graph Analysis

```python
from cobolbreaker.core.analyzer import GraphAnalyzer

analyzer = GraphAnalyzer(cfg)

# Complexity metrics
complexity = analyzer.calculate_complexity()
cyclomatic_complexity = analyzer.cyclomatic_complexity()
cognitive_complexity = analyzer.cognitive_complexity()

# Variable analysis
variable_usage = analyzer.analyze_variable_usage()
data_flow = analyzer.analyze_data_flow()

# Dead code detection
dead_code = analyzer.find_dead_code()
unreachable_code = analyzer.find_unreachable_code()
```

## LLM API

### LLM Client

```python
from cobolbreaker.llm.client import LLMClient

client = LLMClient(config.llm)

# Simple text generation
response = client.generate_text(
    prompt="Explain this COBOL code: ...",
    max_tokens=1000
)

# Structured generation
summary = client.generate_summary(paragraph_code)
business_rules = client.extract_business_rules(paragraph_code)

# Batch processing
summaries = client.batch_generate_summaries(paragraphs)
```

### Caching

```python
from cobolbreaker.llm.cache import LLMPromptCache

cache = LLMPromptCache(config.llm)

# Check cache
cached_response = cache.get(prompt_hash)
if cached_response:
    return cached_response

# Store in cache
cache.store(prompt_hash, response)

# Clear cache
cache.clear()
cache.clear_expired()
```

### Prompt Templates

```python
from cobolbreaker.llm.prompts import PromptTemplates

templates = PromptTemplates()

# Get summary prompt
summary_prompt = templates.get_summary_prompt(
    paragraph_code=code,
    variables=variables,
    context=context
)

# Get business rules prompt
rules_prompt = templates.get_business_rules_prompt(
    paragraph_code=code,
    variables=variables
)

# Custom prompts
custom_prompt = templates.render_template(
    "custom_analysis.j2",
    code=code,
    metadata=metadata
)
```

## Generator API

### Documentation Generator

```python
from cobolbreaker.generators.documentation import DocumentationGenerator

doc_gen = DocumentationGenerator(config.documentation)

# Generate full documentation site
doc_gen.generate_site(analysis_result, output_dir="./docs")

# Generate individual pages
doc_gen.generate_program_page(program_data, output_path="program.html")
doc_gen.generate_data_dictionary(variables, output_path="data-dict.html")

# Custom templates
doc_gen.set_template_path("./custom_templates")
doc_gen.register_template("custom_page.html.j2")
```

### Scaffolding Generator

```python
from cobolbreaker.generators.scaffolding import ScaffoldingGenerator

scaffold_gen = ScaffoldingGenerator(config.scaffolding)

# Generate Java scaffolding
scaffold_gen.generate_java(
    analysis_result, 
    output_dir="./java"
)

# Generate Python scaffolding
scaffold_gen.generate_python(
    analysis_result, 
    output_dir="./python"
)

# Generate single class
java_class = scaffold_gen.generate_java_class(program_data)
python_module = scaffold_gen.generate_python_module(program_data)
```

### Custom Generators

```python
from cobolbreaker.generators.base import BaseGenerator

class CustomGenerator(BaseGenerator):
    def __init__(self, config):
        super().__init__(config)
    
    def generate(self, analysis_result):
        # Custom generation logic
        for program in analysis_result.programs:
            self.generate_program(program)
    
    def generate_program(self, program):
        # Generate custom output
        output = self.render_template(
            "custom.j2",
            program=program
        )
        self.write_file(output, f"{program.name}.custom")

# Register custom generator
generator = CustomGenerator(config)
generator.generate(analysis_result)
```

## Data Models

### Program Model

```python
from cobolbreaker.models import Program, Division, Section, Paragraph

# Create program
program = Program(
    program_id="BANKING",
    name="Banking System",
    description="Core banking operations"
)

# Add divisions
data_division = Division(
    name="DATA DIVISION",
    type="data",
    sections=[]
)
program.add_division(data_division)

# Add sections
file_section = Section(
    name="FILE SECTION",
    paragraphs=[]
)
data_division.add_section(file_section)

# Add paragraphs
main_paragraph = Paragraph(
    name="MAIN-PARAGRAPH",
    code="PERFORM INITIALIZE-DATA",
    summary="Initialize program data",
    business_rules=["Initialize all data structures"],
    read_vars=["WS-DATA"],
    write_vars=["WS-RESULT"]
)
file_section.add_paragraph(main_paragraph)
```

### Variable Model

```python
from cobolbreaker.models import Variable

# Create variable
account_var = Variable(
    name="ACCOUNT-NUMBER",
    pic_clause="PIC X(10)",
    type="String",
    usage="DISPLAY",
    description="Customer account number",
    line_number=45
)

# Add values for 88-level
account_var.add_value("ACTIVE", "A")
account_var.add_value("INACTIVE", "I")

# Set properties
account_var.occurs = 100
account_var.redefines = "OLD-ACCOUNT"
```

### Analysis Result Model

```python
from cobolbreaker.models import AnalysisResult, Metrics

# Create analysis result
result = AnalysisResult(
    project_name="Banking System",
    programs=[program1, program2],
    variables=all_variables,
    copybooks=all_copybooks
)

# Add metrics
metrics = Metrics(
    total_programs=2,
    total_lines=1500,
    total_variables=50,
    avg_complexity=3.5,
    parsing_errors=0
)
result.set_metrics(metrics)
```

## Utilities API

### File Operations

```python
from cobolbreaker.utils.file_utils import FileUtils

# Find COBOL files
cobol_files = FileUtils.find_cobol_files("./src", recursive=True)
copybook_files = FileUtils.find_copybooks("./copybooks")

# Read files with encoding detection
content = FileUtils.read_file_with_encoding("program.cbl")

# Write files with backup
FileUtils.write_with_backup("output.txt", content)

# Directory operations
FileUtils.ensure_directory("./output/temp")
FileUtils.clean_directory("./output/temp")
```

### Type Mapping

```python
from cobolbreaker.utils.type_mapping import TypeMapper

mapper = TypeMapper("java")

# Map COBOL types
java_type = mapper.map_cobol_type("PIC X(10)")  # Returns "String"
java_type = mapper.map_cobol_type("PIC 9(5)")   # Returns "Integer"

# Custom mappings
mapper.add_mapping("PIC CUSTOM", "CustomType")

# Get all mappings
all_mappings = mapper.get_all_mappings()
```

### String Utilities

```python
from cobolbreaker.utils.string_utils import StringUtils

# Case conversion
camel_case = StringUtils.to_camel_case("VARIABLE-NAME")  # "variableName"
snake_case = StringUtils.to_snake_case("VARIABLE-NAME")   # "variable_name"
pascal_case = StringUtils.to_pascal_case("VARIABLE-NAME") # "VariableName"

# COBOL formatting
formatted = StringUtils.format_cobol_identifier("variableName")  # "VARIABLE-NAME"
cleaned = StringUtils.clean_cobol_code("   MOVE A TO B.  ")        # "MOVE A TO B."
```

## Error Handling

### Custom Exceptions

```python
from cobolbreaker.exceptions import (
    CobolBreakerError,
    ParseError,
    ConfigurationError,
    LLMError,
    GenerationError
)

try:
    result = breaker.analyze()
except ParseError as e:
    print(f"Parsing failed: {e}")
    print(f"File: {e.file_path}")
    print(f"Line: {e.line_number}")
except LLMError as e:
    print(f"LLM error: {e}")
    print(f"Retry count: {e.retry_count}")
except CobolBreakerError as e:
    print(f"General error: {e}")
```

### Error Recovery

```python
from cobolbreaker.utils.error_recovery import ErrorRecovery

recovery = ErrorRecovery(config)

# Attempt to recover from parsing errors
recovered_ast = recovery.recover_parse_error(
    file_path="program.cbl",
    error_line=45,
    error_message="Unexpected token"
)

# Continue with partial analysis
if recovered_ast:
    result = breaker.analyze_partial(recovered_ast)
```

## Logging and Monitoring

### Logging Configuration

```python
from cobolbreaker.utils.logging import setup_logging

# Setup logging
setup_logging(
    level="INFO",
    file_path="./logs/cobolbreaker.log",
    console_output=True
)

# Get logger
logger = logging.getLogger("cobolbreaker")
logger.info("Starting analysis")
```

### Performance Monitoring

```python
from cobolbreaker.utils.performance import PerformanceMonitor

monitor = PerformanceMonitor()

# Start monitoring
monitor.start()

# Analyze code
result = breaker.analyze()

# Get metrics
metrics = monitor.get_metrics()
print(f"Analysis time: {metrics.total_time}s")
print(f"Files processed: {metrics.files_processed}")
print(f"API calls made: {metrics.api_calls}")
```

## Integration Examples

### Flask Web Interface

```python
from flask import Flask, request, jsonify
from cobolbreaker import CobolBreaker

app = Flask(__name__)
breaker = CobolBreaker("config.yaml")

@app.route("/analyze", methods=["POST"])
def analyze_code():
    data = request.json
    cobol_code = data.get("code")
    
    try:
        result = breaker.analyze_code(cobol_code)
        return jsonify(result.to_dict())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/programs", methods=["GET"])
def list_programs():
    programs = breaker.get_program_list()
    return jsonify(programs)
```

### CLI Integration

```python
import click
from cobolbreaker import CobolBreaker

@click.command()
@click.option("--config", default="config.yaml", help="Configuration file")
@click.option("--output", default="./output", help="Output directory")
@click.option("--verbose", is_flag=True, help="Verbose output")
def analyze(config, output, verbose):
    """Analyze COBOL codebase."""
    breaker = CobolBreaker(config)
    
    if verbose:
        breaker.set_log_level("DEBUG")
    
    result = breaker.analyze()
    breaker.save_result(result, output)
    
    click.echo(f"Analysis complete. Results saved to {output}")

if __name__ == "__main__":
    analyze()
```

### Batch Processing

```python
from cobolbreaker import CobolBreaker
from pathlib import Path

def process_multiple_projects():
    projects = [
        {"config": "banking.yaml", "output": "./banking"},
        {"config": "insurance.yaml", "output": "./insurance"},
        {"config": "hr.yaml", "output": "./hr"}
    ]
    
    for project in projects:
        print(f"Processing {project['config']}...")
        breaker = CobolBreaker(project['config'])
        result = breaker.analyze()
        breaker.save_result(result, project['output'])
        print(f"Complete: {project['output']}")

if __name__ == "__main__":
    process_multiple_projects()
```

## Testing API

### Unit Test Helpers

```python
from cobolbreaker.testing import TestHelper, MockLLMClient

helper = TestHelper()

# Create test COBOL code
test_code = helper.create_test_program(
    program_id="TEST",
    variables=[
        {"name": "WS-VAR", "pic": "PIC 9(5)", "value": "12345"}
    ],
    paragraphs=[
        {"name": "MAIN", "code": "MOVE 1 TO WS-VAR."}
    ]
)

# Mock LLM responses
mock_llm = MockLLMClient({
    "default_summary": "Test paragraph logic",
    "default_rules": ["Initialize variable"]
})

# Test with mocked components
breaker = CobolBreaker(test_config)
breaker.set_llm_client(mock_llm)
result = breaker.analyze_code(test_code)
```

### Integration Testing

```python
from cobolbreaker.testing import IntegrationTest

class TestBankingSystem(IntegrationTest):
    def setUp(self):
        super().setUp()
        self.setup_test_data("banking_system")
    
    def test_full_analysis(self):
        result = self.breaker.analyze()
        
        self.assertEqual(len(result.programs), 3)
        self.assertGreater(result.metrics.total_lines, 1000)
        self.assertEqual(result.metrics.parsing_errors, 0)
    
    def test_documentation_generation(self):
        result = self.breaker.analyze()
        docs = self.breaker.generate_documentation(result)
        
        self.assertTrue(docs.has_file("index.html"))
        self.assertTrue(docs.has_file("programs/BANKING.html"))
```
