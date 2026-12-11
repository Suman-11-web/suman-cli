# Suman CLI

A small developer portfolio accessible from a terminal. No third-party runtime dependencies; Python 3.9+.

## Run directly

```sh
python3 suman_cli.py projects
```

## Install locally

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
suman projects
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

## Install from GitHub

After publishing this repository publicly as `Suman-11-web/suman-cli`, users with Python, Git and pipx installed can run:

```sh
pipx install git+https://github.com/Suman-11-web/suman-cli.git
suman website
```

Replace the username/repository in the command if different. Alternatively, use `python -m pip install git+https://github.com/Suman-11-web/suman-cli.git` in an activated virtual environment. The repository must actually exist first. No PyPI publication is required.

## Commands

| Command | Description |
|---|---|
| `suman projects` | List selected projects |
| `suman project sampattupay` | Show a project |
| `suman website` | Print portfolio URL |
| `suman github` | Print GitHub profile URL |
| `suman about` | Developer introduction |
| `suman skills` | Technical skills |
| `suman links` | Public links |
| `suman version` | Version |
| `suman help` | Help |

Edit `PROJECTS`, `SKILLS`, `WEBSITE` and `GITHUB` in `suman_cli.py` to update the portfolio. Review all descriptions and URLs before publication. Project links are not checked by the CLI; the commands print local information without network requests. To receive new content after publication, users reinstall or upgrade the package (e.g. `pipx upgrade suman-portfolio-cli`).
