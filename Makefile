# Makefile for CobolBreaker

.PHONY: help install install-dev test test-coverage lint format clean build docs serve-docs

# Default target
help:
	@echo "CobolBreaker Development Commands"
	@echo ""
	@echo "Installation:"
	@echo "  install      Install package in development mode"
	@echo "  install-dev  Install package with development dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  test         Run tests"
	@echo "  test-coverage Run tests with coverage report"
	@echo "  test-integration Run integration tests only"
	@echo "  test-unit    Run unit tests only"
	@echo ""
	@echo "Code Quality:"
	@echo "  lint         Run linting (flake8, mypy)"
	@echo "  format       Format code (black, isort)"
	@echo "  check        Run all quality checks"
	@echo ""
	@echo "Build & Distribution:"
	@echo "  build        Build package"
	@echo "  clean        Clean build artifacts"
	@echo ""
	@echo "Documentation:"
	@echo "  docs         Build documentation"
	@echo "  serve-docs   Serve documentation locally"
	@echo ""
	@echo "Development:"
	@echo "  run          Run CobolBreaker with default config"
	@echo "  validate     Validate configuration"

# Installation
install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pre-commit install

# Testing
test:
	python -m pytest

test-coverage:
	python -m pytest --cov=cobolbreaker --cov-report=html --cov-report=term

test-integration:
	python -m pytest tests/integration/

test-unit:
	python -m pytest tests/unit/

# Code Quality
lint:
	flake8 src/ tests/
	mypy src/

format:
	black src/ tests/
	isort src/ tests/

check: format lint test

# Build & Distribution
build:
	python -m build

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Documentation
docs:
	cd docs && make html

serve-docs:
	cd docs/_build/html && python -m http.server 8000

# Development
run:
	python -m cobolbreaker analyze --config config.yaml

validate:
	python -m cobolbreaker validate --config config.yaml

# Development helpers
setup-dev-env:
	python -m venv venv
	. venv/bin/activate && pip install -e ".[dev]"
	. venv/bin/activate && pre-commit install

# Release helpers
version-patch:
	bump2version patch

version-minor:
	bump2version minor

version-major:
	bump2version major

publish-test:
	python -m build
	python -m twine upload --repository testpypi dist/*

publish:
	python -m build
	python -m twine upload dist/*
