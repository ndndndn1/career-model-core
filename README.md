# career-model-core

        Shared model execution and assurance primitives for career modules.

        Modules:

        - `model-core`
- `assurance-core`

        Every module accepts `{"module": "...", "input": {...}, "run_id": "optional"}`
        through `POST /v1/run`; `GET /healthz` reports readiness. The runtime is deterministic and
        has no network or model dependency. `coverage.json` contains only capability IDs and an
        immutable corpus snapshot ID—never private job-posting text or MongoDB identifiers.

        ```bash
        uv sync --extra dev
        uv run pytest
        uv run ruff check .
        docker compose up --build
        ```
