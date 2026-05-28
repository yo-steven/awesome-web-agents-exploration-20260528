# awesome-web-agents-exploration-20260528

This repo is a learning experiment by Steven Li based on [steel-dev/awesome-web-agents](https://github.com/steel-dev/awesome-web-agents).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `tests/test_validate_contribution.py` (new file, ~50 lines) with unit tests for `normalize_markdown_line`, `normalize_section`, `detect_section`, and the regex `ITEM_LINE_RE`.
- Extended `.github/workflows/lint.yaml` by adding a `tests` job that runs `python3 -m unittest discover -s tests -p "test_*.py"` on every push and pull request.
- No changes to validation scripts themselves.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/steel-dev/awesome-web-agents).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

No upstream license file was detected.

## Upstream attribution

Original project: steel-dev/awesome-web-agents
Upstream commit at fork time: f68261f718ec1fc659c5e3c112c49dec5e36a2ec
