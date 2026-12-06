# ml-data

`ml-data` is the data ingestion, cleaning, and preparation stage of the ML pipeline. Its purpose is to take raw project-specific data, clean it, and output ready-to-use datasets for ML training.  

This submodule forms a self-contained step in the larger ML pipeline:

```
ml-infra → ml-data → ml-training → ml-serving → ml-ui
```

`ml-data` can be run **locally** for development or as part of the **full pipeline** orchestrated via  `execute.sh` from https://github.com/Ben0112358/ml-pipeline.

To get an overview of how all sub-repos in the full pipeline are tied together, refer to https://github.com/Ben0112358/ml-meta. Links to all sub-repos can be found therein as well.

---

## Project Structure

```
ml-data/
├── docker-compose.<project_name>.yaml  # Docker Compose file per project (containerized run)
├── Dockerfile.<project_name>           # Dockerfile per project
├── LICENSE
├── poetry.lock
├── pyproject.toml
├── README.md
├── src/
│   └── ml_data/
│       ├── config.py                   # Global configuration (paths, suffixes)
│       ├── dummy_project/
│       │   ├── clean/                  # Cleaning logic
│       │   ├── ingest/                 # Ingestion logic
│       │   ├── write/                  # Writing cleaned data
│       │   ├── utils/                  # Helper utilities (dummy data etc.)
│       │   ├── __main__.py             # Local dev CLI entrypoint
│       │   └── data.py                 # Core ingestion/clean/write pipeline
│       ├── investing_allocation_optimizer/  # Same layout as dummy_project
│       ├── board_meeting_protocol/     # Same layout; writes a corpus-none marker
│       └── utils/                       # Shared utils (logging, etc.)
└── tests/                              # Unit tests, one folder per project plus utils/
```

Each project has its own `docker-compose.<project_name>.yaml` and `Dockerfile.<project_name>` at the repo root. The projects currently in the repo are `dummy_project`, `investing_allocation_optimizer`, and `board_meeting_protocol`.

---

## Prerequisites

- **OS**: Linux or macOS  
- **Docker**: Installed and running  
- **Python**: 3.13 (`>=3.13,<3.14`); install dependencies with `poetry sync`  
- **Poetry**: 2.x, for dependency management  

Set the base directory where shared ML assets and configs are stored:

```bash
export ML_HOMELAB_ROOT=/absolute/path/to/ml-homelab
```

## Containerized run (more control)

`ml-data` can be run for example in the following way. You may add args as you see fit.

```bash
export ML_HOMELAB_ROOT=/path/to/ml_homelab_root
docker-compose -f docker-compose.<project_name>.yaml -p "<project_name>_<mode>" build --no-cache
docker-compose -f docker-compose.<project_name>.yaml -p "<project_name>_<mode>" up
```

For more control, the following can be exported. The directories are relative to `ML_HOMELAB_ROOT`, which is the only host folder mounted into the container. Any variable that is not set falls back to the default from `docker-compose.<project_name>.yaml`:

| Variable | Default |
|---|---|
| `RAW_DATA_DIR` | `data/raw` |
| `CLEAN_DATA_DIR` | `data/clean` |
| `LOGS_DIR` | `logs/data` |
| `OUTPUT_SUFFIX` | `<project_name>_local` |

```bash
export RAW_DATA_DIR=path/to/raw
export CLEAN_DATA_DIR=path/to/clean
export LOGS_DIR=path/to/logs
export OUTPUT_SUFFIX=some_suffix
```

---
## Python run (less control; simplified)

Run `ml-data` locally with sensible defaults:

```bash
export ML_HOMELAB_ROOT=/path/to/ml_homelab_root
python -m ml_data.<project_name>
```

Or with more control over directories and outputs:

```bash
export ML_HOMELAB_ROOT=/path/to/ml_homelab_root
export RAW_DATA_DIR=path/to/raw
export CLEAN_DATA_DIR=path/to/clean
export LOGS_DIR=path/to/logs
export OUTPUT_SUFFIX=some_suffix

python -m ml_data.<project_name>
```

**Notes**:
- This mode is a lightweight wrapper around docker-compose.<project_name>.yaml for convenience during development.

---

## Adding a New Project
1. Create a folder under `ml_data/` with your project name:

```
src/ml_data/<new_project>/
```

2. Implement the modules (mirroring `dummy_project`):

- `ingest/` → logic for reading raw data  
- `clean/` → cleaning and preprocessing  
- `write/` → saving cleaned data  
- `utils/` → project-specific helpers  
- `data.py` → orchestrates ingest → clean → write  
- `__main__.py` → optional CLI entrypoint for local dev  

3. Add corresponding `docker-compose.<new_project>.yaml` and `Dockerfile.<new_project>`.

4. Set project-specific configuration in `ml_data/config.py` or via environment variables (`RAW_DATA_DIR`, `CLEAN_DATA_DIR`, `LOGS_DIR`, `OUTPUT_SUFFIX`).  

`src/ml_data/dummy_project` is a very simple project which can be studied to learn how it all ties together.

---

## board_meeting_protocol

This project does not ingest a corpus. Ingest and clean are no-ops. The written file is a JSON marker with `corpus` set to `none`, so the later stages still have an artifact to load.

## Testing

Run unit tests with Poetry:

```bash
poetry run pytest tests/
```

CI also checks formatting and lint. Run the same checks locally with:

```bash
poetry run black --check .
poetry run flake8 .
```

## CI

Pull requests and pushes to `main` run lint (`black`, `flake8`), tests (`pytest`), and security checks (Gitleaks, Trivy, CodeQL, Bandit, pip-audit). Trivy, Bandit, and pip-audit **fail the workflow only on HIGH/CRITICAL** findings; fix versions are bumped in `pyproject.toml` when advisories require it. Dependabot opens weekly grouped updates for Python and GitHub Actions.
