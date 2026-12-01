# Contributing

Thanks for considering a contribution to RepoGuard. The project is intentionally small and uses only the Python standard library.

## Before opening a pull request

1. Open an issue or discussion for a larger change so the scope can be agreed on.
2. Keep each change focused and explain the user problem it solves.
3. Update the README when command behavior or supported checks change.
4. Include or update automated checks for behavior that changes.
5. Describe what you changed and how you checked it in the pull request.

Please do not include real credentials, private keys, or personal information in issues, pull requests, or example repositories.

## Development setup

Use Python 3.10 or newer. From the repository root, install the package in editable mode:

```bash
python -m pip install -e .
```

Run the CLI against a repository directory:

```bash
repoguard .
```

## Pull requests

Keep pull requests focused, use a clear title, and include the relevant output or steps used to check the change. Be respectful and assume good intent in project discussions.
