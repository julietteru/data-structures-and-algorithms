# C# Implementation

## Overview

The C# implementation of **alg-dst**, a multi-language repository for studying
algorithms, data structures, problem-solving patterns, and programming
challenges.

## Requirements

- .NET 10 SDK

## Project Structure

```text
c-sharp/
├── AlgDst.slnx
├── Directory.Packages.props
├── algorithms/
├── data-structures/
├── patterns/
├── problems/
└── tests/
    ├── algorithms/
    ├── data-structures/
    ├── patterns/
    └── problems/
```

Each implementation project is a class library. Test projects live separately
under `tests/` and mirror the implementation project structure.

## Central Package Management

NuGet package versions are managed centrally in `Directory.Packages.props`.
Test projects use versionless `PackageReference` entries; update package
versions in the central file rather than in individual project files.

## Building

From the `c-sharp/` directory, build the full solution:

```bash
dotnet build AlgDst.slnx
```

Build an individual implementation project:

```bash
dotnet build algorithms/AlgDst.Algorithms.csproj
```

## Testing

Tests use xUnit. Each implementation file has a matching test class with a
placeholder test, providing a basic check that test discovery and execution
work.

Run all tests from the `c-sharp/` directory:

```bash
dotnet test AlgDst.slnx
```

Run a specific test project:

```bash
dotnet test tests/algorithms/AlgDst.Algorithms.Tests.csproj
dotnet test tests/data-structures/AlgDst.DataStructures.Tests.csproj
dotnet test tests/patterns/AlgDst.Patterns.Tests.csproj
dotnet test tests/problems/AlgDst.Problems.Tests.csproj
```

## Development Status

**Work in progress.** The project and test structures are in place; algorithms,
data structures, patterns, and problems are being implemented incrementally.