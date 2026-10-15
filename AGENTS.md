# Repository Guidelines

## Project Structure & Module Organization

The current checkout contains no source files or project manifest, so its module layout cannot yet be described reliably. As the project is populated, keep application code in clearly named source directories, tests alongside the modules they cover or in a dedicated `tests/` directory, and static assets in an `assets/` or framework-standard public directory. Update this guide when the actual layout is established.

## Build, Test, and Development Commands

No build, test, or local-run commands are defined in the files currently available. Do not assume a particular language or package manager. Once a manifest or task runner is added, document its standard commands here (for example, install dependencies, run the test suite, and start the development server) and use those commands for local changes.

## Coding Style & Naming Conventions

Follow the formatter and lint rules introduced by the project’s language and tooling. Keep names descriptive and consistent with neighboring code; use the ecosystem’s conventional casing for modules, types, functions, and constants. Avoid adding a formatter or style convention in isolation—record repository-wide choices in the relevant configuration and this guide.

## Testing Guidelines

No test framework or test files are present in the available checkout. Add tests using the framework selected by the project, name them according to its conventions, and include the command needed to run them in this section when that setup exists. Cover changed behavior and relevant edge cases.

## Commit & Pull Request Guidelines

Git history is unavailable in this checkout, so there is no verified commit-message convention to follow. Write concise commit subjects that state the change; adopt any established convention when repository history becomes available. Pull requests should explain the purpose and behavior change, summarize validation performed, link related issues when applicable, and include screenshots for user-facing visual changes.

## Security & Configuration

Keep credentials and machine-specific settings out of source control. Provide safe example configuration with secrets clearly marked as placeholders, and document required environment variables when application configuration is added.

## Working With the Project Owner

The owner is building a Telegram bot for hosting videos and wants to do the implementation themselves. Provide design options, explain tradeoffs, and answer questions; do not make project changes or provide working code unless the owner later asks for that help.
