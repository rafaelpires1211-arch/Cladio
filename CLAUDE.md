# CLAUDE.md — AI Assistant Guide for Cladio

This file is read automatically by Claude Code and other AI assistants at the start of every session. Keep it accurate and up to date as the project evolves.

---

## Idioma / Language

**IMPORTANTE: Sempre escreva em português.** Todas as respostas, explicações, mensagens de commit, descrições de pull request, comentários de código e documentação produzidos por assistentes de IA neste repositório devem ser escritos em português (pt-BR). Identificadores de código (nomes de variáveis, funções, arquivos) podem seguir as convenções do ecossistema, mas toda comunicação com o usuário deve ser em português.

---

## Project Overview

**Repository:** `rafaelpires1211-arch/Cladio`
**Status:** Newly initialized — this document establishes baseline conventions.

Update this section once the project's purpose, tech stack, and architecture are defined.

---

## Repository Structure

```
Cladio/
├── CLAUDE.md          # This file — AI assistant guide
├── README.md          # Human-facing project documentation
└── ...                # Project files to be added
```

Update this tree as the project grows. Keep it accurate; AI assistants rely on it to navigate the codebase efficiently.

---

## Development Setup

### Prerequisites

Document required tools here (e.g., Node.js version, Python version, package manager).

### First-time setup

```bash
# Example — replace with actual steps once stack is chosen
git clone https://github.com/rafaelpires1211-arch/Cladio.git
cd Cladio
# install dependencies, set up env vars, etc.
```

### Environment variables

- Copy `.env.example` to `.env` and fill in values before running anything.
- Never commit `.env` or any file containing secrets.
- Document every required variable in `.env.example` with a comment explaining its purpose.

---

## Common Commands

Keep this section current. If a command changes, update it here.

```bash
# Development server
# npm run dev  (or equivalent)

# Run tests
# npm test  (or equivalent)

# Lint & format
# npm run lint
# npm run format

# Build for production
# npm run build
```

---

## Git Workflow

### Branches

| Branch pattern | Purpose |
|---|---|
| `main` | Production-ready code. Never commit directly. |
| `dev` / `develop` | Integration branch (if used). |
| `feature/<short-description>` | New features. |
| `fix/<short-description>` | Bug fixes. |
| `claude/<description>` | Branches created by AI assistants. |

### Commits

- Use [Conventional Commits](https://www.conventionalcommits.org/) format:
  - `feat: add user authentication`
  - `fix: resolve null pointer in payment flow`
  - `docs: update API reference`
  - `refactor: extract email validation helper`
  - `test: add unit tests for auth module`
  - `chore: upgrade dependencies`
- Keep subject lines under 72 characters.
- Write the subject in the imperative mood ("add" not "added").
- Reference issue numbers when relevant: `fix: correct date parsing (#42)`.

### Pull Requests

- All changes go through PRs — never push directly to `main`.
- PR titles follow the same Conventional Commits format.
- At least one reviewer approval is required before merging.
- Squash-merge feature branches to keep `main` history clean.

---

## Code Conventions

Update this section once the tech stack is finalized.

### General

- Prefer clarity over cleverness. Code is read far more than it is written.
- Keep functions and methods small and focused (single responsibility).
- Avoid deeply nested logic — extract early returns or helper functions instead.
- Delete dead code; don't comment it out.

### Naming

- Use descriptive names; avoid abbreviations unless they are universally understood (e.g., `id`, `url`, `api`).
- Boolean variables and functions should read as questions: `isLoading`, `hasPermission`, `canEdit`.
- Constants: `UPPER_SNAKE_CASE`.
- Files: `kebab-case` for most ecosystems; follow the ecosystem's convention (e.g., `PascalCase` for React components).

### Comments

- Comment *why*, not *what*. The code explains what; the comment explains the intent or the non-obvious constraint.
- Remove TODO/FIXME comments by resolving them or tracking them in issues, not leaving them indefinitely.

---

## Testing

- Write tests alongside new code, not as an afterthought.
- Every bug fix should include a regression test.
- Unit tests live next to the code they test (e.g., `foo.test.ts` beside `foo.ts`), or in a `__tests__/` directory following the project's convention.
- Test names should describe the expected behavior: `it("returns null when user is not found")`.
- Aim for meaningful coverage of business logic; avoid testing framework internals.

---

## AI Assistant Instructions

These rules apply specifically to AI coding sessions (Claude Code or similar tools).

### Do

- **Read before editing.** Always read a file before modifying it.
- **Match existing style.** Adopt the indentation, naming, and patterns already in the file you are editing.
- **Ask when uncertain.** If the task is ambiguous or requires a destructive action, ask before proceeding.
- **Keep changes minimal.** Only touch what is necessary for the task. Do not refactor unrelated code.
- **Run tests after changes.** Verify correctness with the test suite before reporting a task as done.
- **Update this file** when new patterns, tools, or conventions are established.

### Do not

- Commit directly to `main`.
- Add comments, docstrings, or type annotations to code you did not change.
- Add speculative abstractions or "future-proof" scaffolding that wasn't requested.
- Delete files without confirmation when their purpose is unclear.
- Commit `.env`, secrets, or credentials under any circumstances.
- Use `--no-verify` to bypass git hooks unless explicitly instructed.
- Force-push without explicit permission.

### Branch for AI work

When creating branches during an AI session, use the prefix `claude/` followed by a short description:
```
claude/add-auth-endpoints
claude/fix-pagination-bug
```

---

## Security

- Never log or expose secrets, tokens, or passwords.
- Sanitize all external input at system boundaries (user input, API responses).
- Use parameterized queries / ORM methods — never concatenate user input into SQL or shell commands.
- Keep dependencies up to date; address high/critical CVEs promptly.

---

## Documentation

- `README.md` is the human-facing entry point. Keep it focused on "what is this and how do I run it."
- `CLAUDE.md` (this file) is for AI assistants and internal team conventions.
- API or architecture documentation goes in `docs/` (create when needed).
- Update documentation in the same PR as the code change it describes.

---

*Last updated: 2026-07-03 — adicionada regra de idioma: sempre escrever em português.*
