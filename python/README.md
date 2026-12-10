# Python — alg-dst

## Overview

The Python implementation of **alg-dst**, a multi-language repository for studying and implementing data structures, algorithms, problem-solving patterns, and programming challenges.

The goal is to build a comprehensive reference of implementations, supported by automated tests and shared test cases across multiple programming languages.

## Project Structure

```text
python/
├── pyproject.toml
├── README.md
├── algorithms/
├── datastructures/
├── patterns/
├── problems/
└── tests/
    ├── algorithms/
    ├── datastructures/
    ├── patterns/
    └── problems/
```

Each algorithm, data structure, pattern, or problem has its own directory containing its implementation.

Tests are kept separately under `tests/`, mirroring the source directory structure.

Python package directories contain an `__init__.py` file to make package boundaries explicit and support predictable imports.

## Technology Stack

| Tool | Purpose |
|---|---|
| Python 3.11+ | Programming language |
| pip | Package and dependency management |
| venv | Isolated development environment |
| pytest | Unit testing framework |
| Hypothesis | Property-based testing |
| Ruff | Linting and code formatting |
| Setuptools | Build backend |

### Why these tools?

**pytest**

A widely adopted Python testing framework with a simple syntax, powerful fixtures, parametrization, and a rich plugin ecosystem.

**Hypothesis**

A property-based testing library that generates test inputs automatically. It helps validate algorithm behavior across a wider range of cases than manually selected examples alone.

**Ruff**

A fast Python linter and formatter. It helps maintain consistent code style, identify common errors, and enforce import organization.

**Setuptools**

The project's build backend, responsible for package discovery and preparing the project for installation.

## Development Environment

### Requirements

- Python 3.11 or newer
- pip

### 1. Create a virtual environment

From the `python/` directory:

```bash
python3 -m venv .venv
```

### 2. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

The terminal should display `(.venv)` when the environment is active.

### 3. Install the project and development dependencies

```bash
python -m pip install -e ".[dev]"
```

This installs the project in editable mode along with its development dependencies.

Editable installation means changes to the source code are reflected without reinstalling the package.

## Testing

Tests are implemented using pytest.

Test files follow the naming convention:

```text
*_test.py
```

Test functions follow:

```text
test_*
```

Run the complete test suite:

```bash
python -m pytest
```

Run tests with verbose output:

```bash
python -m pytest -v
```

### Property-based testing

Hypothesis is used alongside pytest to validate general properties of algorithms and data structures using automatically generated inputs.

## Code Quality

Ruff is used for linting and formatting.

Check for linting issues:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

Check formatting:

```bash
ruff format --check .
```

Format the project:

```bash
ruff format .
```

### Ruff configuration

The project targets Python 3.11 syntax and conventions, with a maximum line length of 88 characters.

Enabled linting rule groups:

- `E`: pycodestyle errors
- `F`: Pyflakes
- `I`: Import sorting
- `B`: flake8-bugbear
- `UP`: pyupgrade

## Test Data

The repository will eventually use shared, language-neutral JSON test fixtures located in the root `test-data/` directory.

These fixtures will be consumed by the Python, Go, C++, and C# implementations to help ensure consistent behavior across languages.

Test fixtures will be added incrementally as individual algorithms and data structures are implemented.

## Development Workflow

1. Implement an algorithm, data structure, pattern, or problem.
2. Add its corresponding tests under `tests/`.
3. Validate behavior using pytest and, where appropriate, Hypothesis.
4. Run Ruff linting and formatting checks.
5. Update documentation as needed.

---

**Project status:** Work in progress. The project structure and development tooling are established; implementations will be added incrementally.