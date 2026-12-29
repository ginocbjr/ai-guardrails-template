# Engineering & AI Agent Guardrails

All coding agents (Claude Code, Codex, Gemini CLI, etc.) must follow these rules:

## 1. Security & Secrets (Non-Negotiable)
- Never read, print, or commit `.env*`, private keys (`*.pem`, `*.key`, `*.jks`), `~/.ssh`, or cloud credentials.
- Never hardcode API keys, tokens, passwords, or internal endpoints. Use environment variables or mock placeholders in tests.
- Never bypass Git hooks (`--no-verify`) or force-push (`git push --force` / `-f`).

## 2. Dependencies & Supply Chain
- Do not add new packages (`package.json`, `pom.xml`, `build.gradle`, `pyproject.toml`, `requirements.txt`) without explicitly justifying why in the PR description.
- Always update lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `poetry.lock`).

## 3. High-Risk Changes (Ask Human Before Editing)
- Auth, authorization, encryption, or session handling (`auth/`, `security/`)
- Database migrations (`migrations/`, `flyway/`, `alembic/`)
- CI/CD workflows (`.github/`), IaC, or guardrail configs (`AGENTS.md`, `.claude/`, `.gitleaks.toml`, `.semgrep/`)

## 4. Mandatory Verification Before Opening a PR
Run the relevant checks for the stack you modified and report exact results:
- **React / JS / TS:** `npm run lint && npx tsc --noEmit && npm test`
- **Python:** `ruff check . && pytest`
- **Java:** `./mvnw test` (or `./gradlew test`)
