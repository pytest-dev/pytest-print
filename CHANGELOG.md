# Changelog

<!-- towncrier release notes start -->

<a name="release-1-4-6"></a>

## 1.4.6 (2026-12-14)

<a name="release-1-4-6-packaging"></a>

### Packaging

- Distribution packagers can set `PYTHON_SBOM_DISABLE=1` to build wheels without installing `python-sbom`
  ([#329](https://github.com/pytest-dev/pytest-print/pull/329)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-5"></a>

## 1.4.5 (2026-12-08)

<a name="release-1-4-5-fixed"></a>

### Fixed

- Show the configured timer when the elapsed time is zero instead of dropping it
  ([#324](https://github.com/pytest-dev/pytest-print/pull/324)) by [@mk78](https://github.com/mk78) and
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-4"></a>

## 1.4.4 (2026-12-04)

<a name="release-1-4-4-fixed"></a>

### Fixed

- Allow creating an indented pretty printer without specifying a new icon
  ([#322](https://github.com/pytest-dev/pytest-print/pull/322)) by [@mk78](https://github.com/mk78) and
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-3"></a>

## 1.4.3 (2026-11-18)

<a name="release-1-4-3-fixed"></a>

### Fixed

- Restore the original module path of public printer types for introspection and pickling
  ([#304](https://github.com/pytest-dev/pytest-print/pull/304)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-3-packaging"></a>

### Packaging

- Every wheel now carries a [PEP 770](https://peps.python.org/pep-0770/) CycloneDX SBOM in its `.dist-info/sboms`
  directory, written at build time by [python-sbom](https://github.com/tox-dev/python-sbom)
  ([#300](https://github.com/pytest-dev/pytest-print/pull/300)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-2"></a>

## 1.4.2 (2026-11-04)

<a name="release-1-4-1"></a>

## 1.4.1 (2026-10-27)

<a name="release-1-4-1-packaging"></a>

### Packaging

- Release through `tox-dev/github-workflows` 6.0.1 with a Nab-generated lock, credit contributors from commit authors,
  and let Dependabot and pre-commit.ci update the hooks ([#275](https://github.com/pytest-dev/pytest-print/pull/275)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-0"></a>

## 1.4.0 (2026-10-10)

<a name="release-1-4-0-added"></a>

### Added

- End support for Python 3.10 ([#268](https://github.com/pytest-dev/pytest-print/pull/268)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-3-0"></a>

## 1.3.0 (2026-07-21)

<a name="release-1-3-0-added"></a>

### Added

- Support Python 3.15 ([#246](https://github.com/pytest-dev/pytest-print/pull/246)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-2-2"></a>

## 1.2.2 (2026-02-11)

<a name="release-1-2-1"></a>

## 1.2.1 (2026-02-11)

<a name="release-1-2-0"></a>

## 1.2.0 (2025-10-09)

<a name="release-1-2-0-added"></a>

### Added

- Support Python 3.14 and end support for Python 3.8 and 3.9
  ([#188](https://github.com/pytest-dev/pytest-print/pull/188)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-1-0"></a>

## 1.1.0 (2025-02-25)

<a name="release-1-1-0-added"></a>

### Added

- Add `pretty_printer` and `create_pretty_printer` fixtures for customizable nested output
  ([#155](https://github.com/pytest-dev/pytest-print/pull/155)) by [@cav71](https://github.com/cav71).

<a name="release-1-1-0-fixed"></a>

### Fixed

- Keep output visible when pytest temporarily disables capture
  ([#153](https://github.com/pytest-dev/pytest-print/pull/153)) by [@oelhammouchi](https://github.com/oelhammouchi).

<a name="release-1-0-2"></a>

## 1.0.2 (2024-09-17)

<a name="release-1-0-1"></a>

## 1.0.1 (2024-09-08)

<a name="release-1-0-1-added"></a>

### Added

- Support Python 3.13 ([#120](https://github.com/pytest-dev/pytest-print/pull/120)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-0-0"></a>

## 1.0.0 (2023-08-25)

<a name="release-0-3-3"></a>

## 0.3.3 (2023-06-28)

<a name="release-0-3-3-fixed"></a>

### Fixed

- Register the plugin under the correct pytest entry point ([#66](https://github.com/pytest-dev/pytest-print/pull/66))
  by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-3-2"></a>

## 0.3.2 (2023-06-16)

<a name="release-0-3-2-added"></a>

### Added

- Support Python 3.12 ([#62](https://github.com/pytest-dev/pytest-print/pull/62)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-3-1"></a>

## 0.3.1 (2021-12-28)

<a name="release-0-3-1-added"></a>

### Added

- End support for Python 3.6 by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-3-0"></a>

## 0.3.0 (2021-06-17)

<a name="release-0-3-0-added"></a>

### Added

- End support for Python 2 ([#17](https://github.com/pytest-dev/pytest-print/pull/17)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-2-1"></a>

## 0.2.1 (2020-10-23)

<a name="release-0-2-1-added"></a>

### Added

- Support Python 3.9 by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-2-0"></a>

## 0.2.0 (2020-08-04)

<a name="release-0-2-0-added"></a>

### Added

- Add the session-scoped `printer_session` fixture by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-1-3"></a>

## 0.1.3 (2019-09-03)

<a name="release-0-1-3-added"></a>

### Added

- Support pytest 5 by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-1-2"></a>

## 0.1.2 (2018-11-29)

<a name="release-0-1-2-added"></a>

### Added

- Add `--print` to enable output regardless of pytest verbosity by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-0-1-1"></a>

## 0.1.1 (2018-11-15)

<a name="release-0-1-1-fixed"></a>

### Fixed

- Support pytest 4 ([#2](https://github.com/pytest-dev/pytest-print/pull/2)) by
  [@shashanksingh28](https://github.com/shashanksingh28).

<a name="release-0-1-0"></a>

## 0.1.0 (2018-04-14)

<a name="release-0-1-0-added"></a>

### Added

- Add the `printer` fixture for visible test progress by [@gaborbernat](https://github.com/gaborbernat).
