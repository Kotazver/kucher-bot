# Project Structure

Proposed layout for the Telegram bot that hosts and serves videos:

```text
kucher-bot/
├── src/
│   ├── bot/                    # Telegram handlers and bot startup
│   │   ├── handlers/           # Commands, callbacks, and message handlers
│   │   ├── keyboards/          # Inline and reply keyboards
│   │   └── middleware/         # Authentication, logging, and shared checks
│   ├── services/               # Video storage, processing, and delivery logic
│   ├── database/               # Models, migrations, and repository helpers
│   ├── config/                 # Environment settings and configuration
│   └── main.*                  # Application entry point
├── tests/
│   ├── unit/                   # Tests for individual modules
│   └── integration/            # Tests involving Telegram or external services
├── assets/                     # Static files and development fixtures
├── scripts/                    # Maintenance and deployment helpers
├── .env.example                # Configuration template without secrets
├── README.md                   # Setup and usage instructions
├── PROJECT_STRUCTURE.md        # This document
└── AGENTS.md                   # Repository contribution guidelines
```

## Responsibilities

- `src/bot` translates Telegram updates into application actions.
- `src/services` contains business logic and should not depend on Telegram message details.
- `src/database` owns persistence and keeps database-specific code in one place.
- `src/config` reads environment variables and exposes validated settings.
- `tests` mirrors the source layout where practical.
- Secrets belong in local environment configuration and must not be committed.

The exact filenames and package structure can be adjusted after choosing the programming language, Telegram framework, database, and video storage provider.
