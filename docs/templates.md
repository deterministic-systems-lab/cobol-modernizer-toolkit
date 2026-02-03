# Template Customization Guide

This guide explains how to customize CobolBreaker's Jinja2 templates for generating documentation and scaffolding code.

## Template System Overview

CobolBreaker uses Jinja2 templates to generate:
- **Documentation**: HTML pages for MkDocs site
- **Scaffolding**: Java classes and Python modules
- **Configuration**: Build files and project metadata

Templates are located in the `templates/` directory:

```
templates/
├── documentation/
│   ├── index.html.j2
│   ├── program.html.j2
│   ├── data-dictionary.html.j2
│   └── analysis.html.j2
├── java/
│   ├── Class.java.j2
│   ├── Method.java.j2
│   ├── pom.xml.j2
│   └── TestClass.java.j2
├── python/
│   ├── module.py.j2
│   ├── function.py.j2
│   ├── requirements.txt.j2
│   └── test_module.py.j2
└── common/
    ├── header.j2
    └── footer.j2
```

## Template Variables

CobolBreaker provides the following variables to templates:

### Program Data
```python
{
    'program_id': string,           # PROGRAM-ID name
    'program_name': string,         # Display name
    'description': string,          # LLM-generated description
    'divisions': list,              # List of divisions
    'sections': list,               # List of sections
    'paragraphs': list,             # List of paragraphs
    'variables': dict,              # Variable definitions
    'copybooks': list,              # Used copybooks
    'calls': list,                  # External program calls
    'file_operations': list,        # File I/O operations
    'control_flow': dict,           # Control flow graph data
    'metrics': dict                 # Analysis metrics
}
```

### Division Data
```python
{
    'name': string,                 # Division name
    'type': string,                 # Division type
    'sections': list,               # Sections in this division
    'line_start': integer,          # Starting line number
    'line_end': integer            # Ending line number
}
```

### Section Data
```python
{
    'name': string,                 # Section name
    'paragraphs': list,             # Paragraphs in this section
    'line_start': integer,          # Starting line number
    'line_end': integer            # Ending line number
}
```

### Paragraph Data
```python
{
    'name': string,                 # Paragraph name
    'code': string,                 # Original COBOL code
    'summary': string,              # LLM-generated summary
    'business_rules': list,         # Extracted business rules
    'read_vars': list,              # Variables read
    'write_vars': list,             # Variables written
    'calls': list,                  # Called paragraphs/programs
    'line_start': integer,          # Starting line number
    'line_end': integer,           # Ending line number
    'complexity_score': integer     # Complexity metric
}
```

### Variable Data
```python
{
    'name': string,                 # Variable name
    'pic_clause': string,           # PIC clause
    'type': string,                 # Mapped type
    'usage': string,                # USAGE clause
    'occurs': integer,              # OCCURS clause
    'redefines': string,           # REDEFINES clause
    'values': list,                 # 88-level values
    'description': string,         # LLM-generated description
    'line_number': integer          # Definition line number
}
```

## Customizing Documentation Templates

### Program Page Template

Create `templates/documentation/program.html.j2`:

```html
---
title: {{ program_name }}
---

# {{ program_name }}

## Overview

{{ description }}

## Program Structure

### Divisions
{% for division in divisions %}
#### {{ division.name }}
{% for section in division.sections %}
- {{ section.name }}
{% endfor %}
{% endfor %}

### Control Flow

```mermaid
graph TD
{% for node in control_flow.nodes %}
    {{ node.id }}["{{ node.label }}"]
{% endfor %}
{% for edge in control_flow.edges %}
    {{ edge.from }} --> {{ edge.to }}
{% endfor %}
```

## Data Dictionary

| Variable | Type | Description |
|----------|------|-------------|
{% for var_name, var_data in variables.items() %}
| {{ var_name }} | {{ var_data.type }} | {{ var_data.description }} |
{% endfor %}

## Business Logic

{% for paragraph in paragraphs %}
### {{ paragraph.name }}

{{ paragraph.summary }}

**Business Rules:**
{% for rule in paragraph.business_rules %}
- {{ rule }}
{% endfor %}

**Variables Used:**
- Reads: {{ paragraph.read_vars|join(', ') }}
- Writes: {{ paragraph.write_vars|join(', ') }}

{% endfor %}
```

### Index Page Template

Create `templates/documentation/index.html.j2`:

```html
---
title: "{{ project_name }} Documentation"
---

# {{ project_name }}

## Overview

{{ project_description }}

## Programs

| Program | Description | Complexity | Lines of Code |
|---------|-------------|------------|---------------|
{% for program in programs %}
| [{{ program.program_name }}]({{ program.program_name }}.html) | {{ program.description[:100] }}... | {{ program.metrics.complexity }} | {{ program.metrics.lines }} |
{% endfor %}

## Analysis Summary

- **Total Programs**: {{ metrics.total_programs }}
- **Total Lines**: {{ metrics.total_lines }}
- **Average Complexity**: {{ metrics.avg_complexity }}
- **Variables Defined**: {{ metrics.total_variables }}

## Navigation

- [Programs](programs/)
- [Data Dictionary](data-dictionary.md)
- [Analysis Metrics](analysis.md)
```

## Customizing Java Templates

### Class Template

Create `templates/java/Class.java.j2`:

```java
package {{ package_name }};

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

/**
 * {{ description }}
 * 
 * Generated from COBOL program: {{ program_id }}
 * Generation timestamp: {{ timestamp }}
 */
public class {{ class_prefix }}{{ program_name|camel_case }}{{ class_suffix }} {
    
    // Data Division variables
{% for var_name, var_data in variables.items() %}
    /** {{ var_data.description }} */
    private {{ var_data.type }} {{ var_name|camel_case }};
{% endfor %}

    // Constructors
    public {{ class_prefix }}{{ program_name|camel_case }}{{ class_suffix }}() {
        // Default constructor
    }
    
{% for paragraph in paragraphs %}
    /**
     * {{ paragraph.summary }}
     * 
{% for rule in paragraph.business_rules %}
     * {{ rule }}
{% endfor %}
     * 
     * Original COBOL paragraph: {{ paragraph.name }}
     */
    public void {{ paragraph.name|camel_case }}() {
        // TODO: Implement business logic from {{ paragraph.name }}
        // Original code:
        // {{ paragraph.code|indent(8) }}
        
        throw new UnsupportedOperationException("Method not yet implemented");
    }
    
{% endfor %}
    // Getters and Setters
{% for var_name, var_data in variables.items() %}
    public {{ var_data.type }} get{{ var_name|camel_case|capitalize }}() {
        return {{ var_name|camel_case }};
    }
    
    public void set{{ var_name|camel_case|capitalize }}({{ var_data.type }} {{ var_name|camel_case }}) {
        this.{{ var_name|camel_case }} = {{ var_name|camel_case }};
    }
{% endfor %}
}
```

### Maven POM Template

Create `templates/java/pom.xml.j2`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
         http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <groupId>{{ group_id }}</groupId>
    <artifactId>{{ artifact_id }}</artifactId>
    <version>{{ version }}</version>
    <packaging>jar</packaging>

    <name>{{ project_name }}</name>
    <description>{{ description }}</description>

    <properties>
        <maven.compiler.source>11</maven.compiler.source>
        <maven.compiler.target>11</maven.compiler.target>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.junit.jupiter</groupId>
            <artifactId>junit-jupiter</artifactId>
            <version>5.9.2</version>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <version>3.11.0</version>
                <configuration>
                    <source>11</source>
                    <target>11</target>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

## Customizing Python Templates

### Module Template

Create `templates/python/module.py.j2`:

```python
"""
{{ description }}

Generated from COBOL program: {{ program_id }}
Generation timestamp: {{ timestamp }}
"""

from decimal import Decimal
from typing import List, Dict, Optional


class {{ class_prefix }}{{ program_name|title_case }}{{ class_suffix }}:
    """
    {{ description }}
    """
    
    def __init__(self):
        """Initialize the {{ program_name }} class."""
{% for var_name, var_data in variables.items() %}
        # {{ var_data.description }}
        self.{{ var_name|snake_case }}: {{ var_data.type }} = None
{% endfor %}
    
{% for paragraph in paragraphs %}
    def {{ paragraph.name|snake_case }}(self) -> None:
        """
        {{ paragraph.summary }}
        
{% for rule in paragraph.business_rules %}
        {{ rule }}
{% endfor %}
        
        Original COBOL paragraph: {{ paragraph.name }}
        
        Raises:
            NotImplementedError: Method not yet implemented
        """
        # TODO: Implement business logic from {{ paragraph.name }}
        # Original code:
        # {{ paragraph.code|indent(8) }}
        
        raise NotImplementedError("Method not yet implemented")
    
{% endfor %}
    # Properties
{% for var_name, var_data in variables.items() %}
    @property
    def {{ var_name|snake_case }}(self) -> {{ var_data.type }}:
        """Get {{ var_name }} - {{ var_data.description }}."""
        return self._{{ var_name|snake_case }}
    
    @{{ var_name|snake_case }}.setter
    def {{ var_name|snake_case }}(self, value: {{ var_data.type }}) -> None:
        """Set {{ var_name }} - {{ var_data.description }}."""
        self._{{ var_name|snake_case }} = value
{% endfor %}
```

### Requirements Template

Create `templates/python/requirements.txt.j2`:

```txt
# Generated requirements for {{ project_name }}
# Generation timestamp: {{ timestamp }}

# Core dependencies
pytest>=7.0.0
pytest-cov>=4.0.0
black>=23.0.0
flake8>=6.0.0
mypy>=1.0.0

# Type hints
types-requests>=2.28.0
types-setuptools>=67.0.0

# Documentation
sphinx>=6.0.0
sphinx-rtd-theme>=1.2.0
```

## Custom Filters

CobolBreaker provides custom Jinja2 filters:

### String Manipulation
```jinja2
{{ variable_name|camel_case }}     # Convert to camelCase
{{ variable_name|snake_case }}     # Convert to snake_case
{{ variable_name|title_case }}     # Convert to TitleCase
{{ variable_name|upper_case }}     # Convert to UPPER_CASE
{{ variable_name|capitalize }}     # Capitalize first letter
```

### Code Formatting
```jinja2
{{ code_block|indent(4) }}         # Indent by 4 spaces
{{ text|wordwrap(80) }}            # Wrap at 80 characters
{{ text|truncate(100) }}           # Truncate to 100 characters
```

### Type Conversion
```jinja2
{{ cobol_type|to_java_type }}     # Convert COBOL to Java type
{{ cobol_type|to_python_type }}   # Convert COBOL to Python type
{{ pic_clause|analyze_pic }}      # Analyze PIC clause
```

## Template Inheritance

Use Jinja2 template inheritance for shared elements:

### Base Template
Create `templates/common/base.html.j2`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}{{ project_name }}{% endblock %}</title>
    <link rel="stylesheet" href="assets/style.css">
</head>
<body>
    <header>
        <h1>{{ project_name }}</h1>
        <nav>
            <a href="index.html">Home</a>
            <a href="programs/">Programs</a>
            <a href="data-dictionary.html">Data Dictionary</a>
        </nav>
    </header>
    
    <main>
        {% block content %}{% endblock %}
    </main>
    
    <footer>
        <p>Generated by CobolBreaker on {{ timestamp }}</p>
    </footer>
</body>
</html>
```

### Child Template
Create `templates/documentation/program.html.j2`:

```html
{% extends "common/base.html.j2" %}

{% block title %}{{ program_name }} - {{ project_name }}{% endblock %}

{% block content %}
<h1>{{ program_name }}</h1>

{{ description }}

<!-- Rest of the program content -->
{% endblock %}
```

## Testing Templates

Test your templates with sample data:

```python
from jinja2 import Environment, FileSystemLoader
import yaml

# Load sample data
with open('sample_data.yaml', 'r') as f:
    sample_data = yaml.safe_load(f)

# Setup Jinja2 environment
env = Environment(
    loader=FileSystemLoader('templates'),
    trim_blocks=True,
    lstrip_blocks=True
)

# Register custom filters
env.filters['camel_case'] = to_camel_case
env.filters['snake_case'] = to_snake_case

# Render template
template = env.get_template('java/Class.java.j2')
output = template.render(**sample_data)

print(output)
```

## Best Practices

1. **Keep Templates Simple**: Avoid complex logic in templates
2. **Use Filters**: Move data transformation to custom filters
3. **Template Inheritance**: Use inheritance for shared elements
4. **Documentation**: Comment complex template sections
5. **Testing**: Test templates with sample data
6. **Validation**: Validate generated code compiles
7. **Version Control**: Keep templates in version control

## Advanced Features

### Conditional Rendering
```jinja2
{% if generate_tests %}
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class {{ class_name }}Test {
    @Test
    public void test{{ method_name|capitalize }}() {
        // TODO: Add test implementation
    }
}
{% endif %}
```

### Loop Controls
```jinja2
{% for variable in variables %}
    {{ variable.name }}: {{ variable.type }}
    {% if not loop.last %}, {% endif %}
{% endfor %}
```

### Template Macros
```jinja2
{% macro method_signature(paragraph) %}
public void {{ paragraph.name|camel_case }}() {
{% endmacro %}

{% for paragraph in paragraphs %}
{{ method_signature(paragraph) }}
    // Method implementation
}
{% endfor %}
```

### Error Handling
```jinja2
{% if paragraph.summary %}
    {{ paragraph.summary }}
{% else %}
    <!-- No summary available for {{ paragraph.name }} -->
{% endif %}
```
