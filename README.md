# match-video-agent

An AI agent project I am building on top my another ML project, Soccer Action Recognition

An AI agent answers questions in plain english about full soccer match videos, for exmaple: 
    "Show me every corner in the second half", or "clip all the shots"

The agent plans what to look for and queries a database of detected match events. It does this through my own MCP Server.

It then reasons and returns the timestamps and highlight clips. I measure accuracy against SoccerNet's human-made labels.


## Setup

Requirements: macOS or Linux, [Docker Desktop](https://www.docker.com/products/docker-desktop/), and Homebrew.

```bash
brew install uv gitleaks
git clone https://github.com/Veer1201/match-video-agent.git
cd match-video-agent
uv sync --all-groups                 # create .venv from uv.lock
uv run pre-commit install            # ruff + gitleaks before every commit
cp .env.example .env                 # then fill in real values
docker compose up -d --wait          # Postgres on localhost:5433
uv run --group data python scripts/download_labels.py   # SoccerNet labels into data/
uv run --env-file .env python scripts/hello_claude.py   # check the API key
```

`data/` and `.env` are git-ignored. SoccerNet labels are downloaded, never committed.
