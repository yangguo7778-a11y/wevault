# Repository Guidelines

## Project Structure & Module Organization
This repository is currently in MVP planning. The committed files today are [`README.md`](/home/zhou/code/wevault/README.md) and [`AGENT.md`](/home/zhou/code/wevault/AGENT.md), which define the target architecture. Contributors should follow the planned layout in `README.md`: `app/` for FastAPI backend code, `web/` for the minimal HTML/JS frontend, and `tests/` for automated tests. Inside `app/`, keep concerns separated by layer: `api/`, `services/`, `agent/`, `graph/`, `llm/`, `data/`, `memory/`, `tools/`, and `schemas/`.

## Build, Test, and Development Commands
No runnable build or test commands are committed yet. When scaffolding the MVP, standardize around the stack described in `README.md`:

- `uvicorn app.main:app --reload` to run the FastAPI server locally
- `pytest` to run the backend test suite
- `docker compose up --build` to start the local integrated environment

Add new commands to `README.md` as soon as they become real, and avoid introducing parallel toolchains for the same task.

## Coding Style & Naming Conventions
Target Python 3.11. Use 4-space indentation, type hints on public functions, and small, single-purpose modules. Prefer `snake_case` for files, functions, and variables, `PascalCase` for classes, and clear route names such as `chat.py` or `sessions.py`. Keep business logic out of FastAPI route handlers; route files should validate I/O and delegate to `services/`, `agent/`, or `graph/`.

## Testing Guidelines
Place tests under `tests/`, mirroring the application structure, for example `tests/api/test_chat.py`. Favor focused `pytest` tests for service logic, graph behavior, and API contracts. Add at least one verification path for each behavior change, especially around session persistence, tool calls, and SQL safety.

## Commit & Pull Request Guidelines
Git history is not available in this workspace, so no repository-specific commit convention can be inferred. Use short, imperative commit messages such as `Add session store scaffold` or `Implement chat health endpoint`. PRs should describe scope, list validation performed, link related issues, and include request/response examples or screenshots for API/frontend changes.

## Security & Configuration Tips
Keep secrets in `.env`; never hardcode API keys or database credentials. For the MVP data layer, default to read-only SQL operations and document any configuration added to `core/config.py` or `.env.example`.

## 文档更新要求
完成任何任务后：
- 必须更新 `docs/TASKS.md` 中对应任务状态
- 若阶段进度发生变化，更新 `docs/ROADMAP.md`
- 若接口、启动方式或目录结构变化，更新 `README.md`
- 若未更新文档，必须说明原因
