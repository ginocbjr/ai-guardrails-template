# AI Guardrails Starter Kit (GitHub)

A model-agnostic, drop-in guardrails template for software engineering teams using AI coding tools (**Claude Code, Codex CLI/Desktop, Claude Desktop, Gemini CLI, Internal LLM**) without requiring vendor admin access or direct LLM APIs.

Designed for polyglot repos using **React (FE)** and **Java / Python / JS / TS (BE)**.

## What's Included

| File | Purpose |
| :--- | :--- |
| `AGENTS.md` / `CLAUDE.md` | Shared coding, security, dependency, and verification rules for all agents |
| `.claudeignore` / `.geminiignore` | Prevents `.env*`, keys, and credential files from entering agent context |
| `.ai-guardrails/hooks/guard_tool.py` | Shared deterministic blocker for dangerous shell commands and sensitive paths |
| `.ai-guardrails/hooks/log_tool.py` | Shared redacted local JSONL tool-call logger (`.ai-logs/agent-trace.jsonl`) |
| `.claude/settings.json` | Claude Code deny-list + `PreToolUse` / `PostToolUse` hooks |
| `.gemini/settings.json` | Gemini CLI `AGENTS.md` context + `BeforeTool` / `AfterTool` hooks |
| `.codex/config.toml` | OpenAI Codex workspace-write sandbox + `network_access = false` + approval policy |
| `.gitleaks.toml` | Secret scanner config (MIT CLI) + placeholder rule for internal company keys |
| `.semgrep/ai-guardrails.yml` | Starter AST security rules for React/TS, Python, and Java |
| `.github/CODEOWNERS` | Requires senior/COE review on high-risk app paths and guardrail configs |
| `.github/pull_request_template.md` | AI assistance disclosure and human verification checklist |
| `.github/workflows/ai-guardrails.yml` | Unbypassable GitHub Actions PR gate (Gitleaks + Semgrep + Dependency Review) |

## Quick Adoption (5 Minutes)

1. Copy these files into your target repository root.
2. Update `@your-org/...` team handles in `.github/CODEOWNERS`.
3. Update the `company-internal-llm-key` regex in `.gitleaks.toml` (or remove it if unused).
4. Ensure `.ai-logs/` is in your repository's `.gitignore`.
5. Enable **GitHub Branch Protection / Rulesets** on `main`:
   - Enable **Require a pull request before merging** and **Require review from Code Owners**.
   - Enable **Require status checks to pass** and select:
     - `Secret Scan (Gitleaks)`
     - `SAST & Policy Scan (Semgrep)`
     - `Dependency & Supply Chain Review`
   - Disable **Force pushes** and **Allow bypassing** for non-admins.

> **Note on Dependency Review:** `actions/dependency-review-action` requires GitHub's Dependency Graph to be enabled (**Repo → Settings → Code security**). For private repos without GitHub Advanced Security, replace that job with OSS `npm audit`, `pip-audit`, or OWASP Dependency-Check.
