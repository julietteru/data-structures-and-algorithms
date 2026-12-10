# Responsible AI Usage

## 1. Purpose

This project uses Artificial Intelligence (AI) tools selectively to support the learning and engineering process.

The objective is to leverage AI to improve documentation quality, support independent test planning, and generate test data without outsourcing problem-solving, test implementation, or algorithm development.

AI is treated as an auxiliary engineering tool. Its outputs are suggestions that require human review, validation, and understanding before being incorporated into the project.

This document establishes the principles, permitted use cases, limitations, and validation practices governing AI usage throughout the repository.

## 2. Guiding Principles

AI usage in this project follows five principles:

- **Human ownership:** Implementation, test code, architectural decisions, and technical understanding remain the developer's responsibility.
- **Test independence:** Test scenarios should challenge implementations independently rather than accommodate their assumptions.
- **Learning first:** AI should strengthen the learning process, not bypass it.
- **Critical evaluation:** AI-generated content must be reviewed and validated before acceptance.
- **Transparency:** AI assistance should be acknowledged where relevant.

## 3. Permitted Use Cases

AI assistance is currently limited to three primary areas.

### 3.1 Documentation

AI may be used to assist with:

- Drafting and improving technical documentation.
- Explaining theoretical concepts and algorithmic approaches.
- Organizing technical content and improving clarity.
- Reviewing explanations for completeness and consistency.
- Suggesting references and additional learning resources.

All documentation must be reviewed for technical accuracy. The developer remains responsible for understanding and validating the concepts being documented.

### 3.2 Test Planning

AI may assist with identifying and organizing test scenarios before implementation begins.

This includes suggesting:

- Happy paths and expected behavior.
- Unhappy paths and invalid inputs.
- Boundary conditions and edge cases.
- Algorithmic invariants and properties.
- Performance-related scenarios and complexity considerations.
- Branch coverage and relevant execution paths, including considerations related to cyclomatic complexity.
- Potential failure conditions and unusual input combinations.

The purpose is to challenge assumptions and identify scenarios that might otherwise be overlooked.

AI is responsible for helping plan what should be tested, not writing the actual test code.

### 3.3 Test Data Generation

Once test scenarios have been reviewed and agreed upon, AI may generate language-neutral test data.

This includes:

- Input datasets.
- Expected outputs.
- Boundary and edge-case fixtures.
- Invalid input examples.
- Larger datasets for performance-oriented experiments.

Generated data is stored in the repository's shared `test-data/` directory and can be consumed by all supported language implementations.

All generated fixtures and expected outputs must be independently validated before acceptance.

### 3.4 Pull Request Review

AI-assisted code review tools, such as GitHub Copilot Code Review, may be used to provide an additional perspective on proposed changes.

Their purpose is to identify potential issues that might be overlooked during development and provide constructive feedback before changes are merged.

AI-assisted reviews may help identify:

- Potential logical errors and incorrect assumptions.
- Missing edge cases and boundary conditions.
- Performance concerns and algorithmic complexity issues.
- Memory management and resource handling problems.
- Language-specific conventions and best practices.
- Readability, maintainability, and consistency issues.
- Potential regressions introduced by a change.

AI-generated review comments are treated as suggestions, not authoritative findings.

Every comment must be evaluated independently. Suggested changes should only be accepted when their correctness and relevance can be established.

AI reviews do not replace developer ownership, manual verification, or the repository's pull request and testing requirements. The developer remains responsible for reviewing the changes and deciding whether they are ready to merge.

## 4. Integration with Test-Driven Development

The project follows a test-first development approach inspired by the Red-Green-Refactor cycle.

The intended workflow is:

1. **Select a problem:** Choose an algorithm, data structure, problem-solving pattern, or programming challenge.
2. **Analyse test requirements:** Work with AI to identify the scenarios that should be covered, including happy paths, unhappy paths, edge cases, invariants, and performance considerations.
3. **Generate test data:** Once the scenarios are established, use AI to generate the corresponding language-neutral fixtures and expected outputs in `test-data/`.
4. **Implement the tests:** Write the actual test code independently in the language being studied, using its testing framework and conventions.
5. **Red:** Run the tests against an empty or minimal implementation and confirm that they fail as expected.
6. **Implement the solution:** Develop the algorithm or data structure until the tests pass.
7. **Refactor:** Improve the implementation while preserving the passing test suite.
8. **Evaluate:** Review correctness, time and space complexity, and potential limitations.

### Test Independence

To preserve test independence:

- Initial test planning and data generation must not be based on an existing solution implementation.
- Expected outputs must be established independently of the implementation.
- Test code must be written by the developer.
- Validated test cases must not be modified merely to accommodate an implementation.
- Additional scenarios and fixtures may be introduced when new weaknesses or edge cases are discovered.
- Test failures must be investigated rather than automatically treated as implementation defects.

The purpose is to establish an independent reference for evaluating the solution while allowing the developer to learn the testing practices of each language.

## 5. Validation and Accountability

AI-generated content can contain factual errors, incomplete reasoning, incorrect assumptions, or invalid expected outputs.

For this reason:

- Generated test scenarios must be reviewed before acceptance.
- Expected outputs must be independently verified.
- Generated datasets must be checked for consistency with the problem requirements.
- Documentation must be checked against reliable technical references where appropriate.
- Suggested complexity analyses must be supported by an understanding of the algorithm.
- No generated content should be incorporated blindly.

The developer is ultimately accountable for the correctness, quality, and integrity of everything committed to the repository.

## 6. Restrictions

AI tools are not intended to:

- Generate complete algorithm or data structure implementations for direct submission.
- Write the actual unit test or integration test code.
- Replace the developer's problem-solving and implementation work.
- Justify incorrect behavior by modifying valid expected results.
- Replace independent verification with unverified generated outputs.
- Make architectural or technical decisions without developer evaluation.

AI assistance is permitted for project boilerplate, configuration, and initial documentation where appropriate. This exception does not extend to the implementation and testing exercises that constitute the project's learning objectives.

The focus remains on understanding the problem, writing the tests, developing the solution, and being able to explain and defend the implementation.

## 7. Transparency

AI assistance is acknowledged as part of the development process.

Where relevant, significant AI-assisted contributions to documentation, test planning, or test data should be documented.

The purpose of transparency is to make the development process understandable and distinguish supporting AI contributions from the developer's test implementation and technical decisions.

## 8. Guiding Statement

**AI should help define the challenge, not solve it.**

The objective is to use AI to challenge assumptions, identify meaningful test scenarios, and generate independent test data while preserving the developer's responsibility for writing tests, implementing solutions, and understanding the underlying concepts.