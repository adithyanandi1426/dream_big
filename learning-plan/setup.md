# One environment: setup and daily use

## Prerequisites

- Python 3.11 or 3.12 from [python.org](https://www.python.org/downloads/). During Windows installation, enable the Python launcher/PATH option.
- Git and an editor. Docker is optional for the database and Kafka labs.
- Network access to install packages. A model API key is optional and should only be used if permitted by your organization's policies.

## Create the one environment

Run these commands from the repository root (`dream_big`). Create `.venv` once; install all course packages into it:

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import sys; print(sys.executable)"
```

If PowerShell blocks activation, use the current-user execution policy only if permitted on your machine, or run the commands below without activation. Do not change organization-managed policy to bypass controls.

### Windows Command Prompt

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import sys; print(sys.executable)"
```

### macOS / Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import sys; print(sys.executable)"
```

The printed executable must point to `dream_big/.venv`. If it does not, stop and select the repository's `.venv` interpreter in the editor.

## Every later session

Open the repository root, activate this existing `.venv`, and run labs from any subfolder without creating another environment:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest
```

```bash
source .venv/bin/activate
python -m pytest
```

From any folder, the interpreter can also be called directly: `.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on macOS/Linux. Use that interpreter for notebooks too. Do not run `venv`, `virtualenv`, or environment-creation commands inside `labs/` or `projects/`.

## Credentials and local services

1. Copy `.env.example` only if you need to add one locally; do not commit `.env`.
2. Put provider keys in environment variables or an ignored `.env` file. Never paste secrets into source, notebooks, command history, prompts, tests, or telemetry.
3. Labs should run their core checks with deterministic local fakes. A paid API key is optional unless you choose the live-provider extension.
4. PostgreSQL/pgvector and Kafka require separate local services or an approved sandbox; those are not Python environments. Use synthetic data, and stop local services when finished.

## Reproducibility and troubleshooting

- Check `python --version` and `python -m pip --version`; both should refer to `.venv`.
- Check imports using the root environment: `python -c "import langchain, langgraph; print('imports ok')"`.
- If an install fails, record the Python version, failing package, and full error before changing dependencies. Do not create a second venv as a workaround.
- `requirements.txt` gives supported version ranges for the learning stack. For a reproducible deployment, generate and review a lockfile for the target OS/Python after the stack is stable.
- Restart the editor kernel after selecting the interpreter. Confirm the notebook kernel executable also points inside `.venv`.
