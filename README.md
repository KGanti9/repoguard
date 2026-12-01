# RepoGuard

RepoGuard is a small, offline command-line checklist for repository basics. It checks for common project files such as a README, license, contribution guide, tests, and continuous integration workflow, then prints clear next steps for anything missing.

It does not inspect source code for vulnerabilities, verify licenses, or guarantee that a project is safe or ready to release. It only checks whether a short list of files and folders exists.

## Requirements

- Python 3.10 or newer

## Install

From a clone of this repository:

```bash
python -m pip install .
```

## Use

Check the current directory:

```bash
repoguard
```

Check a different project and print machine-readable JSON:

```bash
repoguard ./path/to/project --format json
```

Passing checks show the matching path relative to the inspected directory.
In JSON, the `matched_path` field is `null` when the check finds no match.

By default, missing items are warnings and the command exits successfully. Use strict mode in a script if you want any warning to produce exit code `1`:

```bash
repoguard --strict
```

RepoGuard prints a summary, but it does not create or change files in the inspected repository.

## What it checks

| Check | Looks for |
| --- | --- |
| Project overview | A root `README.md` |
| License | A root `LICENSE` or `LICENSE.md` |
| Ignore rules | A root `.gitignore` |
| Contribution guide | A root `CONTRIBUTING.md` or `.github/CONTRIBUTING.md` |
| Security reporting | A root `SECURITY.md` or `.github/SECURITY.md` |
| Tests | A root `tests/`, `test/`, or `spec/` directory |
| Continuous integration | A workflow file under `.github/workflows/` |

These checks are intentionally simple: a file's presence does not mean its contents are complete or correct. Treat the output as a checklist, not a score or security audit.

## Development

The package uses only the Python standard library. See [CONTRIBUTING.md](CONTRIBUTING.md) for the current development notes.

## License

RepoGuard is released under the MIT License. See [LICENSE](LICENSE).
