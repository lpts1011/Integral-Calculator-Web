# Working on Integral Calculator Web

## Development

Use Python 3.13 in a virtual environment and Node.js 20 or later. Run the checks from the repository root.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r python/requirements-ci.txt -c web/tests/parity-constraints.txt 'ruff>=0.17,<0.18'
ruff check .
ruff format --check .
(cd python && python3 -m unittest discover -s tests)
(cd web/tests && npm ci && npx playwright install chromium && npm test)
```

The Playwright setup builds the site and calculates reference answers with this repository's Python engine. It uses `python3` by default. Set `PYTHON` or `PARITY_PYTHON` to override the interpreter. Browser tests cover offline updates, recovery, numerical results and mobile layouts. The test server uses port 8765.

Use the [web issue tracker](https://github.com/lpts1011/Integral-Calculator-Web/issues) for browser problems. Include the version from the status bar, browser and operating system, expression, limits, selected method and expected result. For calculation fixes, add a regression case in `python/tests/` or `python/web_parity_cases.py`.

## Publish a web release

1. Update `VERSION` using two numbers such as `8.2`. Update the README and move the changes into a dated section in CHANGELOG.md. The desktop project has its own version numbers.
2. Open a pull request. Wait for lint, Python and browser checks, then squash merge it. GitHub Actions builds a fresh site on main and deploys it to GitHub Pages.
3. Check the live version, a calculation with a graph, and an offline reload. The Pages workflow can also be run manually.
4. Create a GitHub release on the tested commit with a matching tag such as `v8.2` and the dated changelog entry. Attach the static site archive from the Pages build. Preserve the directory structure when serving it over HTTPS or localhost.

Keep the Pyodide lock file and parity constraints in sync when updating scientific libraries. The service worker uses the application version and file hashes to refresh the page and a separate Pyodide cache for the pinned runtime.
