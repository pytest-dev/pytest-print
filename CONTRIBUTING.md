# Contributing

Use a feature branch and open a pull request against `main`. Add a Markdown file under `changelog.d` for a user-facing
change. The filename may start with a short name, so you do not need a PR number before opening the pull request. The
release preparation step links merged fragments to their squash PRs.

Name files `<name>.<category>.md`. The available categories are `feature` (new capabilities and Python version additions
or removals), `change` (changed behavior), `bugfix`, `doc`, `breaking`, `security`, `performance`, `deprecation`,
`removal`, and `packaging`. Write one change per file, with a short sentence from the user's point of view. Do not add a
fragment for CI, tooling, or dependency maintenance unless the change affects users. Maintainers can apply the
`skip news` label to such PRs. Bot PRs without fragments receive that label automatically.

Do not write credits into a fragment. The changelog credits the authors and co-authors of the merged commits, and
release preparation runs `release-creator contributors` to list first-time contributors.

Run `tox run -e fix`, `tox run -e type`, `tox run -e pkg_meta`, and `tox run -e 3.15` before requesting review. The
release workflow calculates the next version from the pending fragments. `feature` changes select a minor version;
`breaking` changes select a major version; all other categories select a patch version. The maintainer can choose an
explicit bump for exceptional cases.

## Build a wheel without an SBOM

Wheels include a software bill of materials (SBOM) by default. If your distribution lacks
[python-sbom](https://pypi.org/project/python-sbom/), set `PYTHON_SBOM_DISABLE=1` to skip generation. You still need
[python-sbom-backend](https://pypi.org/project/python-sbom-backend/) to start the build.

For a [non-isolated build](https://build.pypa.io/en/stable/), install `build` and the packages in
`[build-system].requires`. From the unpacked source distribution, run

```bash
PYTHON_SBOM_DISABLE=1 python3 -m build --wheel --no-isolation
```

## Tests

Add a test for every new feature and bug fix: a fix needs a test that fails without it. A change without a test needs a
reason in the pull request description. Run the suite with `tox run -e 3.15`, which fails below 100% coverage. Pass
pytest arguments after `--` to run a subset, for example `tox run -e 3.15 -- tests/test_print.py`.
