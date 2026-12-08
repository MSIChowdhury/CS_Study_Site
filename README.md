# CS 1342 Final Revision Guide

A static, self-paced revision site for an introductory Python course (CS 1342, Programming for Scientists & Engineers).
It has short lessons with code you can run in the page, multiple-choice quizzes and mock finals in the course's exam layout, open-ended practice problems with model answers, and two printable cheat sheets.
It runs on GitHub Pages with no server and no accounts.

Live site: <https://msichowdhury.github.io/CS_Study_Site/>

<!-- TODO: Add a screenshot of the dashboard (plan, readiness strip, unit list) -->

## Design highlights

- **No backend.** The site is plain HTML, CSS and JavaScript in `site/`. Profiles and progress live in the visitor's `localStorage` (`cs1342_progress:<name>`), with JSON export and import on the profile page.
- **Python in the browser.** Lesson code runs in [Pyodide](https://pyodide.org/) v0.26.4 inside a Web Worker (`site/js/py-worker.js`). A program that runs longer than 5 seconds is stopped by terminating the worker.
- **Generated, executed content.** The 263 multiple-choice questions and 54 open-ended problems are written in Python (`tools/`). The generators run every code snippet with real Python in a separate process and refuse to write output if any answer, error or trace table is wrong. The generated files are committed, because Pages serves `site/` as is, and CI fails if they drift from the generators.
- **Checked cheat sheets.** The two PDFs are built from Python (`cheatsheets/`), executing every example they print, then laid out with WeasyPrint. They are published at fixed URLs, with a last-updated date, so students re-download from the same link.
- **Offline mode.** `start.py` (standard library only) serves `site/` on `127.0.0.1` and runs code with the local Python in a temporary folder with a 5-second limit. It accepts code-run requests only from its own host and origin, with a custom header.
- **Safe updates for a live site.** A test pins the keys students' progress is saved under (unit ids, lesson counts, exam keys, problem ids). Asset URLs carry a `?v=N` version so browsers load an update as a whole.

## Architecture

```mermaid
flowchart LR
  subgraph tools["tools/ (Python)"]
    ES[examstyle.py] --> ESJ[site/js/content/examstyle.js]
    AN[analytical.py + analytical_problems.py] --> ANJ[site/js/content/analytical.js]
    PUB[publish_cheatsheets.py] --> DL[site/downloads/*.pdf + downloads.js]
  end
  subgraph cs["cheatsheets/ (Python)"]
    B[build_cheatsheet1.py / build_cheatsheet10.py] --> H[HTML] --> W[print_weasy.py] --> PDF[PDFs]
  end
  PDF --> PUB
  U[site/js/content/unit01-10.js<br>lessons] --> APP
  ESJ --> APP[site/ single-page app<br>app.js, quiz.js, core.js]
  ANJ --> APP
  DL --> APP
  APP <--> LS[(localStorage<br>profiles + progress)]
  APP <--> PY[Pyodide Web Worker]
  APP -. offline .-> SP[start.py<br>local Python]
```

The generators execute snippets with `python -I` in a temporary directory. Their output records what each snippet prints, so it depends on the Python version (CI uses 3.12).

## Quickstart

Prerequisites: Python 3.10 or newer to run the site. Development (`make build`, `make test`) needs Python 3.12, because the generated content records what Python 3.12 prints, and Node 18+.

```bash
git clone https://github.com/MSIChowdhury/CS_Study_Site.git
cd CS_Study_Site
make run
```

`make run` (or `python3 start.py`) serves the site on <http://127.0.0.1:8642/> (or the next free port), opens your browser, and runs lesson code with your local Python. Press Ctrl+C to stop. On Windows and macOS, students can double-click the launchers in `scripts/` instead.

<!-- TODO: Add a short demo GIF: create a profile, run a lesson example, answer a quiz question -->

## Usage

| Page | Route |
| --- | --- |
| Study plan and progress | `#/` |
| Lesson *i* of unit *n* / unit quiz | `#/unit/<n>/<i>`, `#/quiz/<n>` |
| Checkpoints, exam-style tests, mock finals | `#/exam/cp1`, `#/exam/style1`, `#/exam/mock1`, … |
| Open-ended problems and practice papers | `#/analytical`, `#/analytical/paper/<1-4>` |
| Cheat sheet downloads | `#/cheatsheets` |
| In-browser self-test (runs every example and question) | `#/selftest` |

<!-- TODO: Add a screenshot of a multiple-choice question with feedback -->
<!-- TODO: Add a screenshot of an analytical problem with its model answer revealed -->

### Configuration

The site has no configuration. The offline launcher reads two optional environment variables:

| Variable | Default | Effect |
| --- | --- | --- |
| `CS1342_PORT` | first free port from 8642 | Port for `start.py` |
| `CS1342_NO_BROWSER` | unset | If set, `start.py` does not open a browser |

There are no secrets or API keys, so there is no `.env` file.

### Updating content

| Change | Command |
| --- | --- |
| Questions (`tools/examstyle.py`) or problems (`tools/analytical_problems.py`) | `make build` |
| A cheat sheet (`cheatsheets/build_cheatsheet*.py`) | `make setup-pdf` once, then `make pdf` and `make publish` |

After changing anything under `site/`, raise the `?v=` number on every script and stylesheet in `site/index.html`. Don't rename unit ids, reorder lessons, or rename exam or problem ids: students' saved progress is keyed on them, and `make test` will fail.

## Project structure

```
site/                  the deployed static site (GitHub Pages serves this folder)
  index.html
  js/                  app.js (router, pages), quiz.js (quiz engine), core.js (helpers, code runner), py-worker.js
  js/content/          unit01-10.js (lessons); examstyle.js, analytical.js, downloads.js (generated)
  downloads/           the two cheat sheet PDFs
tools/                 content generators and the PDF publisher
cheatsheets/           cheat sheet builders (output is git-ignored)
tests/                 Python unittest + Node test runner checks
scripts/               double-click launchers for start.py
start.py               offline launcher
.github/workflows/     ci.yml (lint + tests), pages.yml (deploy site/)
```

## Development and testing

```bash
make setup    # create .venv with ruff (requirements-dev.txt)
make lint     # ruff check, ruff format --check, node --check on every site script
make test     # python3 -m unittest discover -s tests && node --test tests/
make build    # regenerate site/js/content (fails if any answer is wrong)
make format   # ruff format
```

What the tests cover:

- `tests/test_tools.py`: the generators' `--check` mode (committed content is current), both cheat sheet builds (every printed example is right), and the offline launcher's code runner (output, input, errors, timeout).
- `tests/content.test.mjs`: loads the real site scripts in a sandbox and checks every question, the size of every checkpoint, exam and mock, the 100-point exam-style tests, the analytical problems and papers, the download files, and the saved-progress key contract in `tests/fixtures/progress-contract.json`.

`#/selftest` on the running site re-runs every lesson example and question in the browser's Python.

## Deployment

`.github/workflows/pages.yml` publishes `site/` on every push to `main`. It requires **Settings → Pages → Source: GitHub Actions**. GitHub Pages may serve cached files for about 10 minutes after a deploy.

## License

See [LICENSE](LICENSE).
