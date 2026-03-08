# Full-stack Scaffold

This template includes:

+ A `FastAPI` backend in `backend/`
+ A `React + Vite + TypeScript` frontend in `frontend/`

## Quick Start (recommended: Dev Container)

The easiest way to work on this project is with a [Dev Container](https://containers.dev/). No need to install Python, Node, or `uv` on your host.

1. **Open in container**  
   In VS Code or Cursor: **Dev Containers: Reopen in Container** (or use the command palette and choose “Reopen in Container”). The first build will install the base image, Node 20, Python 3.11, run the post-create script (install `uv`, `uv sync` in `backend/`, `npm install` in `frontend/`), and install recommended extensions.

2. **Run the app**  
   Once the container is ready, use two terminals:

   **Terminal 1 — backend:**

   ```bash
   cd backend
   uv run uvicorn main:app --reload
   ```

   **Terminal 2 — frontend:**

   ```bash
   cd frontend
   npm run dev
   ```

   + Backend: `http://127.0.0.1:8000`  
   + Frontend: `http://localhost:5173`

   On first backend startup, the SQLite database `backend/data.db` is created automatically.

## Local development (without Dev Container)

If you prefer to run everything on your host:

### Prerequisites

+ Python `3.11+`
+ Node.js `18+`
+ `npm`
+ `uv` for Python dependency management

If you do not already have `uv` installed, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### Install dependencies

From the project root:

```bash
cd backend
uv sync
```

This creates a virtual environment in `backend/.venv` and installs dependencies from `pyproject.toml` and `uv.lock`.

Then:

```bash
cd ../frontend
npm install
```

### Run the app

Same as in the container: run the backend and frontend in two terminals (see commands under **Quick Start** above).

## Useful Commands

+ Backend tests: `cd backend && uv run pytest`
+ Frontend lint: `cd frontend && npm run lint`
+ Frontend production build: `cd frontend && npm run build`
