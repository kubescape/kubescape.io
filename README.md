# kubescape.io

Source repository for the [kubescape.io](https://kubescape.io) documentation website, built with [MkDocs](https://www.mkdocs.org/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Local Development

**Prerequisites:** Python 3.10 (see `runtime.txt`) and `pip`.

```bash
pip install -r requirements.txt
mkdocs serve
```

Open `http://127.0.0.1:8000/` to preview your changes live. Run `mkdocs build` to generate the static site in `site/`.

## Repository Structure

- `docs/` — Documentation pages, blog posts, assets, and stylesheets
- `overrides/` — Custom MkDocs Material theme overrides
- `scripts/` — Link checking, control index generation, and `llms.txt` preprocessing
- `tests/` — Python (`unittest`) and Node (`*.test.cjs`) test suites
- `netlify/` — Edge functions (content negotiation for `/llms.txt` and Markdown copies)

## Checks & Tests

```bash
python -B -m unittest discover -s tests -p 'test_*.py' -v
node --test tests/markdown-negotiation.test.cjs
python -m mkdocs build --strict --clean
python scripts/check_links.py internal --site-dir site
```

PRs to `main` are validated by the [Documentation integrity](.github/workflows/documentation-integrity.yml) workflow using Python 3.10 and `Pipfile.lock`.

<details>
<summary>Reproducing the exact CI environment & AI agent access details</summary>

CI exports hashed requirements from `Pipfile.lock` via `pipenv==2026.10.2` and runs:
- `python scripts/check_links.py external --site-dir site` for advisory external link checks (static exceptions live in `scripts/linkcheck-inventory.json`).
- `mkdocs-llmstxt` (pinned to `0.5.0`) + `scripts/llmstxt_preprocess.py` to publish `/llms.txt` and per-page Markdown copies, served via `netlify/edge-functions/markdown.js` based on `Accept` headers.
- Optional deploy verification with `npx -y afdocs@0.20.0 check <site URL> --format scorecard --max-links 1000 --max-concurrency 3 --request-delay 200`.

</details>

## Contributing

1. Fork this repository, create a branch, and preview your changes locally with `mkdocs serve`.
2. Read the [contributing guide](CONTRIBUTING.md) and open a Pull Request against `main`.

## Deployment

Hosted on [Netlify](https://www.netlify.com/integrations/github/). Pushes to `main` are built and published automatically.

## Contributors

<a href="https://github.com/kubescape/kubescape.io/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=kubescape/kubescape.io" alt="Contributors" />
</a>
