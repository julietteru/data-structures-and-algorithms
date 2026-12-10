# Contributing Guidelines

## 1. Overview

This document defines the development conventions and contribution workflow for the **data-structures-and-algorithms** repository.

The goal is to maintain a consistent, traceable, and maintainable development process across all supported programming languages while respecting the conventions and idioms of each language.

Although this is primarily a personal learning project, the repository follows practices commonly used in professional software development.

## 2. Development Principles

### 2.1 Language-Specific Conventions

Each language project should follow the established conventions, idioms, and best practices of its respective ecosystem.

This includes:

- Naming conventions and code organization.
- Project and package structure.
- Appropriate use of language features and standard libraries.
- Testing frameworks and testing conventions.
- Formatting, linting, and static analysis.

Consistency should be maintained within each language project without forcing identical implementation patterns across different languages.

Refer to the README inside each language directory for its specific tooling and development configuration.

### 2.2 Test-Driven Development

New implementations should follow the project's test-first development approach.

The expected workflow is:

1. Select an algorithm, data structure, pattern, or problem.
2. Identify the scenarios and edge cases that need to be covered.
3. Generate and validate shared test data where applicable.
4. Write the tests.
5. Implement the solution.
6. Refactor and evaluate the implementation.

For further details about AI-assisted test planning and data generation, refer to [RESPONSIBLE_AI.md](./RESPONSIBLE_AI.md).

## 3. Branching Strategy

All development work should be performed on dedicated branches. Direct commits to `main` are not part of the normal development workflow.

### 3.1 Feature Branches

Feature branches are used for new functionality, including:

- New algorithms.
- New data structures.
- New problem-solving patterns.
- New programming challenges.
- Improvements that introduce new capabilities.

Suggested naming convention:

```text
feature/<language>/<description>
```

Examples:

```text
feature/python/merge-sort
feature/cpp/binary-search
feature/csharp/linked-list
```

### 3.2 Bugfix Branches

Bugfix branches are used to correct existing behavior, including:

- Incorrect algorithm implementations.
- Failing or incomplete tests.
- Incorrect edge-case handling.
- Documentation errors.
- Configuration issues.

Suggested naming convention:

```text
bugfix/<language>/<description>
```

Examples:

```text
bugfix/go/merge-sort-boundary
bugfix/python/linked-list-removal
bugfix/cpp/binary-search-overflow
```

### 3.3 Stacked Pull Requests

Stacked pull requests are encouraged whenever work naturally builds upon previous changes.

They are particularly useful when:

- An implementation requires an earlier structural or foundational change.
- A feature is large enough to benefit from smaller, independently reviewable changes.
- Multiple related changes need to be delivered incrementally.

Each PR in a stack should have a clearly defined scope and remain independently understandable.

Dependent PRs should target the preceding branch until their dependencies are merged. Once the preceding PR is merged into `main`, the dependent PR should be retargeted to `main`.

## 4. Commit Conventions and Git Hooks

All commits must follow the [Conventional Commits 1.0.0 specification](https://www.conventionalcommits.org/en/v1.0.0/).

This convention provides a consistent commit history, improves traceability, and makes it easier to understand the purpose of individual changes.

### 4.1 Commit Message Format

Commit messages must follow this structure:

```text
<type>(<scope>): <description>
```

The scope is optional and should identify the affected area or language when relevant.

Examples:

```text
feat(python): implement merge sort
fix(cpp): handle empty arrays in binary search
test(go): add linked list edge cases
docs(readme): update project overview
chore(csharp): configure xUnit
refactor(python): simplify merge operation
```

The following commit types are supported:

| Type | Purpose |
|---|---|
| `feat` | Introduces new functionality or implementations |
| `fix` | Corrects bugs or unexpected behavior |
| `docs` | Documentation changes |
| `test` | Adds or modifies tests |
| `refactor` | Restructures code without changing behavior |
| `perf` | Improves performance |
| `build` | Build system or dependency changes |
| `ci` | Continuous integration configuration |
| `chore` | General maintenance and configuration |
| `revert` | Reverts a previous commit |

Breaking changes can be indicated by adding `!` after the type or scope:

```text
feat(csharp)!: change linked list API
```

### 4.2 Git Hooks

The repository uses native Git hooks to validate commit messages and enforce the Conventional Commits format.

Hooks are maintained under the `.githooks/` directory and are version-controlled alongside the repository.

After cloning the repository, activate the hooks by running:

```bash
git config core.hooksPath .githooks
```

The `commit-msg` hook validates commit messages before they are accepted.

Commits that do not follow the required format will be rejected.

Git hooks run locally and can be bypassed, so contributors are expected to follow the convention even when hooks are not enabled.

## 5. Pull Request Guidelines

All changes must be submitted through a pull request.

### 5.1 Target Branch

- All completed changes must ultimately be merged into `main`.
- Direct pushes to `main` should be avoided.
- Every change must have an associated PR to preserve traceability and provide a reviewable development history.

### 5.2 Pull Request Scope

Pull requests should be:

- **Self-contained:** Include all changes necessary for the proposed functionality or fix.
- **Focused:** Address one clearly defined objective.
- **Single-language:** Implementation PRs should target one programming language at a time.
- **Traceable:** Clearly describe the purpose and reasoning behind the changes.

Changes across multiple language implementations should be submitted as separate PRs, even when they implement the same algorithm or data structure.

Stacked PRs are encouraged when these changes have dependencies or benefit from incremental delivery.

### 5.3 Pull Request Description

Every PR should include:

- A clear title describing the change.
- The motivation and purpose of the change.
- A summary of the implementation or modifications.
- Tests added or updated.
- Test execution results.
- Relevant documentation updates.
- Links to related issues or dependent PRs, where applicable.

## 6. Testing and Quality Requirements

Automated testing is a required part of the contribution workflow.

Before a PR can be merged:

- All relevant tests must pass.
- The repository's required automated test checks must complete successfully.
- Linting and formatting checks must pass where configured.
- No existing tests should be removed or weakened simply to accommodate an implementation.
- Changes to shared test data must preserve consistency across supported languages.

### Continuous Integration

Pull requests must run the automated test suites through GitHub Actions or the repository's configured CI platform.

All required checks must pass before merging into `main`.

The intention is to establish automated quality gates that help prevent regressions and maintain consistency across language implementations.

## 7. Documentation

Documentation should be updated alongside relevant changes.

Depending on the scope, this may include:

- Language-specific README files.
- Algorithm and data structure explanations.
- Complexity analysis.
- Usage examples.
- Test descriptions and assumptions.
- Shared project documentation.

Documentation should accurately reflect the current implementation and its behavior.

## 8. Responsible AI Usage

AI-assisted development must follow the principles defined in [RESPONSIBLE_AI.md](./RESPONSIBLE_AI.md).

In particular:

- AI may assist with documentation, test planning, and test data generation.
- Test code and algorithm implementations are written by the developer.
- AI-generated content must be reviewed and validated before being committed.

## 9. Contribution Philosophy

The repository prioritizes learning, correctness, maintainability, and traceability.

Contributions should demonstrate an understanding of the problem being addressed and follow the conventions of the language in which the solution is implemented.

The objective is not simply to accumulate implementations, but to build a reliable and well-documented engineering reference.