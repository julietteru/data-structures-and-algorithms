# Data Structures and Algorithms

[![Go CI](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/go-ci.yml/badge.svg?branch=main)](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/go-ci.yml)
[![Python CI](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/python-ci.yml/badge.svg?branch=main)](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/python-ci.yml)
[![C++ CI](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/cpp-ci.yml/badge.svg?branch=main)](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/cpp-ci.yml)
[![.NET CI](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/c-sharp-ci.yml/badge.svg?branch=main)](https://github.com/julietteru/data-structures-and-algorithms/actions/workflows/c-sharp-ci.yml)

[![Go Coverage](https://codecov.io/gh/julietteru/data-structures-and-algorithms/branch/main/graph/badge.svg?flag=go)](https://codecov.io/gh/julietteru/data-structures-and-algorithms)
[![Python Coverage](https://codecov.io/gh/julietteru/data-structures-and-algorithms/branch/main/graph/badge.svg?flag=python)](https://codecov.io/gh/julietteru/data-structures-and-algorithms)
[![C++ Coverage](https://codecov.io/gh/julietteru/data-structures-and-algorithms/branch/main/graph/badge.svg?flag=cpp)](https://codecov.io/gh/julietteru/data-structures-and-algorithms)
[![C# Coverage](https://codecov.io/gh/julietteru/data-structures-and-algorithms/branch/main/graph/badge.svg?flag=csharp)](https://codecov.io/gh/julietteru/data-structures-and-algorithms)

A multi-language learning and engineering project focused on studying, implementing, testing, and comparing data structures, algorithms, problem-solving patterns, and programming challenges.

The goal is to build a comprehensive technical reference while strengthening problem-solving skills and exploring the differences between programming languages and their ecosystems.

## Objectives

- Develop a solid understanding of fundamental and advanced data structures and algorithms.
- Practice implementing solutions across multiple programming languages.
- Explore language-specific features, idioms, performance, and memory management.
- Strengthen problem-solving skills through progressively challenging exercises.
- Apply test-driven development (TDD) to validate implementations.
- Build a reusable collection of implementations supported by independent test data and technical documentation.

## Supported Languages

| Language | Directory | Testing |
|---|---|---|
| Go | [`go/`](./go/) | Go testing |
| Python | [`python/`](./python/) | pytest |
| C++ | [`c++/`](./c++/) | GoogleTest |
| C# | [`c-sharp/`](./c-sharp/) | xUnit |

Each language has its own project configuration, development tooling, implementation conventions, and testing framework.

For installation instructions, dependencies, and language-specific commands, refer to the README inside each project directory.

## Repository Structure

```text
data-structures-and-algorithms/
│
├── go/
├── python/
├── c++/
├── c-sharp/
│
├── README.md
├── CONTRIBUTING.md
├── RESPONSIBLE_AI.md
└── .gitignore
```

Each language project organizes its implementations into four main categories:

- **Algorithms:** Sorting, searching, graph algorithms, dynamic programming, and other techniques.
- **Data Structures:** Arrays, linked lists, stacks, queues, trees, graphs, hash tables, and more.
- **Patterns:** Reusable problem-solving approaches and techniques.
- **Problems:** Practical programming challenges and exercises.

Individual implementations have their own directories, while tests are maintained separately in a mirrored directory structure.

## Testing Approach

This project follows a test-first development approach inspired by the Red-Green-Refactor cycle.

Tests are designed and implemented before the corresponding solution. This encourages independent validation of expected behavior and helps reduce implementation bias.

The testing strategy includes:

- Unit testing and parameterized test cases.
- Edge-case and boundary-condition coverage.
- Property-based testing where appropriate.
- Shared, language-neutral test data to validate equivalent implementations across languages.

Test scenarios and shared test data are planned independently of the implementation. The actual test code and algorithm implementations are written by the developer.

## Engineering Principles

The project prioritizes:

- **Correctness:** Implementations should be validated against independently established expected behavior.
- **Maintainability:** Code should follow the conventions and best practices of each programming language.
- **Traceability:** Changes are developed through dedicated branches and pull requests.
- **Consistency:** Equivalent implementations should be evaluated against shared test data where applicable.
- **Continuous learning:** Every implementation should contribute to a deeper understanding of the underlying concepts.

## AI-Assisted Development

AI tools are used selectively to support documentation, test planning, and test data generation.

They help identify scenarios that implementations should cover and generate independent test fixtures. However, test code and algorithm implementations are written by the developer.

All AI-generated content must be reviewed and validated before being incorporated into the repository.

For further details, see [Responsible AI Usage](./RESPONSIBLE_AI.md).

## Development Workflow

All changes follow the repository's contribution guidelines:

- Feature branches for new implementations and improvements.
- Bugfix branches for corrections.
- Pull requests targeting `main`.
- One language per implementation PR.
- Stacked pull requests encouraged when changes depend on one another.
- Automated tests and configured quality checks must pass before merging.

For additional details, see [Contributing Guidelines](./CONTRIBUTING.md).

## Project Tracking

Development progress, planned implementations, and ongoing work are tracked through [GitHub Projects](https://github.com/users/julietteru/projects/2).

Individual tasks are tracked through GitHub Issues, with pull requests providing traceability from requirements to implementation.

## Project Status

This repository is a work in progress.

The initial project structures and development configurations are established. Implementations, shared test fixtures, automated workflows, and additional documentation will be introduced incrementally.

---

*Built as a continuous learning and engineering project.*