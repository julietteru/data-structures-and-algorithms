# C# Implementation

## Overview

The C# implementation of **alg-dst**, a multi-language repository for studying algorithms, data structures, problem-solving patterns, and programming challenges.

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

Each implementation project is a class library. Test projects live separately under `tests/` and mirror the implementation project structure.

## Testing Architecture

The project uses **xUnit v3** as its testing framework and **Microsoft.Testing.Platform (MTP)** as its test platform.

### Why Microsoft.Testing.Platform?

MTP was selected over the traditional VSTest platform for the following reasons:

- **Modern architecture:** MTP provides a more streamlined and extensible testing platform.
- **Native .NET 10 integration:** The .NET 10 SDK supports running MTP tests directly through `dotnet test`.
- **Extensibility:** Functionality such as code coverage and test reporting can be added through dedicated extensions.
- **xUnit v3 support:** xUnit v3 provides native integration with MTP.

The test runner is configured in `global.json`:

```json
{
  "test": {
    "runner": "Microsoft.Testing.Platform"
  }
}
```

This ensures that local development and CI use the same test platform.

For more information:
- [Microsoft.Testing.Platform](https://learn.microsoft.com/en-us/dotnet/core/testing/microsoft-testing-platform-intro)
- [Migrating from VSTest to MTP](https://learn.microsoft.com/en-us/dotnet/core/testing/migrating-vstest-microsoft-testing-platform)
- [xUnit v3 and MTP](https://xunit.net/docs/getting-started/v3/microsoft-testing-platform)

## Central Package Management

NuGet package versions are managed centrally in `Directory.Packages.props`.

Test projects use versionless `PackageReference` entries; update package versions in the central file rather than in individual project files.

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

Tests use xUnit v3. Each implementation file has a matching test class with a placeholder test, providing a basic check that test discovery and execution work.

Run all tests from the `c-sharp/` directory:

```bash
dotnet test --solution AlgDst.slnx
```

Run a specific test project:

```bash
dotnet test --project tests/algorithms/AlgDst.Algorithms.Tests.csproj
dotnet test --project tests/data-structures/AlgDst.DataStructures.Tests.csproj
dotnet test --project tests/patterns/AlgDst.Patterns.Tests.csproj
dotnet test --project tests/problems/AlgDst.Problems.Tests.csproj
```

## Code Coverage

Code coverage is collected using **Coverlet.MTP**, the Microsoft Testing Platform integration for Coverlet.

### Why Coverlet?

Coverlet was selected over Microsoft's built-in code coverage extension because it offers a wider range of output formats and flexible coverage filtering.

Supported formats include:

- JSON
- Cobertura
- OpenCover
- LCOV
- TeamCity

This allows coverage results to be consumed by different tools and CI integrations without tying the project to a single reporting format.

The test projects use the `coverlet.MTP` package, and coverage collection is enabled through the `--coverlet` option.

For example:

```bash
dotnet test --solution AlgDst.slnx --coverlet \
  --coverlet-output-format json \
  --coverlet-output-format cobertura
```

### CI Reporting

The CI workflow uses ReportGenerator to consolidate the individual Cobertura reports into a single machine-readable JSON summary.

The resulting `Summary.json` is uploaded as a CI artifact. HTML reports are intentionally omitted to keep the artifact lightweight and suitable for further automated processing.

For more information:
- [Coverlet](https://github.com/coverlet-coverage/coverlet)
- [Coverlet MTP integration](https://github.com/coverlet-coverage/coverlet/blob/master/Documentation/Coverlet.MTP.Integration.md)
- [ReportGenerator](https://github.com/danielpalme/ReportGenerator)

## Development Status

**Work in progress.** The project and test structures are in place; algorithms, data structures, patterns, and problems are being implemented incrementally.