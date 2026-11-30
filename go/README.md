# Go Implementation

## Overview

This directory contains the Go implementations of the data structures, algorithms, algorithmic patterns and application problems in this repository.

## Requirements

- Go (see `go.mod` for the language version)

## Project Structure

```text
go/
├── go.mod
├── algorithms/
├── data-structures/
├── patterns/
├── problems/
└── tests/
```

Implementation files live directly in their grouping directory, with one
`.go` file per topic. Matching test files live under `tests/` and use Go's
`_test.go` suffix so `go test` discovers them.

## Setup

Initialize dependencies:

```bash
go mod tidy
```

## Running Tests

Run all tests:

```bash
go test ./...
```

Run a specific test package:

```bash
go test ./tests/algorithms/sorting
```

Run tests with verbose output:

```bash
go test -v ./...
```

## Static Analysis

```bash
go vet ./...
```

## Formatting

```bash
gofmt -w .
```

## Conventions

- One algorithm or data structure per implementation file.
- Tests are maintained separately under `tests/`, grouped like their
  implementation packages.
- Generated test stubs are skipped until their implementations are added.
- Each algorithm must have documented time and space complexity.
- Shared test fixtures are maintained in the repository's root `test-data/` directory.
- Implementations should use idiomatic Go.
