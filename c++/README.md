# alg-dst — C++

C++ implementation of algorithms, data structures, problem-solving patterns, and programming challenges.

This project is part of the **alg-dst** multi-language repository, which aims to provide consistent implementations and tests across Go, Python, C++, and C#.

## Objectives

- Build a comprehensive catalog of algorithms and data structures, from fundamentals to advanced concepts.
- Explore different problem-solving patterns and their practical applications.
- Practice C++ programming and software engineering concepts.
- Maintain consistent behavior across language implementations through shared test cases.
- Document algorithmic complexity, implementation details, and relevant trade-offs.

## Project Structure

```text
cpp/
├── CMakeLists.txt
├── README.md
├── algorithms/
├── datastructures/
├── patterns/
├── problems/
└── tests/
```

Each implementation has its own directory containing its header (`.hpp`) and source (`.cpp`) files where applicable.

Tests are maintained separately under `tests/`, mirroring the source directory hierarchy.

## Technology Stack

| Technology | Purpose |
|---|---|
| C++20 | Programming language standard |
| Apple Clang / Clang | C++ compiler |
| CMake | Build system generator |
| GoogleTest | Unit testing framework |
| CTest | Test discovery and execution |

## Build System: CMake

CMake is used to configure and generate the build instructions for the project.

It coordinates the compiler, linker, and build system, allowing the project to be built consistently across supported platforms.

CMake is responsible for:

- Configuring the C++ standard and compiler options.
- Discovering implementation source files.
- Building the `alg-dst` static library.
- Managing external dependencies.
- Configuring and registering test executables.

### Why CMake?

CMake was selected because it is widely used in professional C++ development, supports multiple platforms and build systems, and scales well as the project grows.

## Testing Framework: GoogleTest

GoogleTest is used for unit testing.

It was selected for its:

- Professional adoption and established ecosystem.
- Parameterized testing capabilities.
- Test fixtures and assertion support.
- Integration with CMake.
- GoogleMock support for future mocking requirements.

### CTest

CTest is CMake's test execution infrastructure. It discovers and runs the GoogleTest cases registered by the project.

GoogleTest provides the testing framework; CTest coordinates test execution.

## Requirements

- A C++20-compatible compiler.
- CMake 3.20 or newer.
- Git.
- Internet connection for the initial GoogleTest download.

## Building the Project

Run these commands from the `cpp/` directory.

### Configure

```bash
cmake -S . -B build
```

### Build

```bash
cmake --build build
```

## Running Tests

Run all registered tests:

```bash
ctest --test-dir build --output-on-failure
```

Run the test executable directly:

```bash
./build/alg-dst_tests
```

List discovered tests:

```bash
ctest --test-dir build -N
```

## Shared Test Data

The project uses shared JSON fixtures stored in the root repository's `test-data/` directory.

These fixtures provide common test inputs and expected outputs across all language implementations, helping maintain consistent behavior.

C++ tests consume these fixtures through GoogleTest.

## Development Status

**Work in Progress**

The project structure and initial CMake/GoogleTest integration are established. Algorithm and data structure implementations are being developed incrementally.