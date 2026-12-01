# MahaSahayak AI — Day 1 Starter

A beginner-friendly local starter for the farmer-focused MahaSahayak AI MVP.

## Day 1 scope

- Define the farmer-assistance problem and initial requirements.
- Start a local FastAPI backend.
- Add a basic health-check endpoint.
- Keep scheme and application data fictional until official requirements are verified.

## Safety boundaries

- Do not enter or store government portal passwords or OTPs in this project.
- Do not automate CAPTCHA, login, or application submission.
- Do not use real Aadhaar, bank, land, or other personal documents during development.
- No paid services are needed for this starter.

## Requirements

- Python 3.11 or 3.12
- Git
- Visual Studio Code (recommended)

## Run on Windows PowerShell

Open PowerShell in this folder and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

If PowerShell blocks activation, use this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

If Python 3.12 is not installed, check `py --list` and use an installed Python 3.11+ version instead.

## Verify

Open these local URLs in your browser:

- http://127.0.0.1:8000/ — welcome message
- http://127.0.0.1:8000/health — health-check response
- http://127.0.0.1:8000/docs — interactive API documentation

Stop the server with `Ctrl+C` in the terminal.

## Git setup

```powershell
git init
git add .
git commit -m "chore: initialize MahaSahayak AI project"
```

Before committing, configure your Git identity if needed:

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Do not commit `.env`, secrets, credentials, or real user documents.

## Project layout

```text
MahaSahayak-AI/
├── backend/
│   └── app/
│       └── main.py
├── data/
│   └── sample_schemes/
├── docs/
│   ├── problem-statement.md
│   └── requirements.md
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Day 1 definition of done

- [ ] Python and Git are available in the terminal.
- [ ] Virtual environment is created and activated.
- [ ] Dependencies install successfully.
- [ ] FastAPI server starts locally.
- [ ] `/health` returns `{"status":"ok"}`.
- [ ] Git repository is initialized and the first commit is created.

## Git branches and environments

See [docs/git-and-environments.md](docs/git-and-environments.md) for the branch strategy (`develop` → `staging` → `main`), pull-request promotion flow, local branch commands, and the CI workflow.

Run local automated tests with:

```powershell
pip install -r requirements-dev.txt
python -m pytest -q
```
