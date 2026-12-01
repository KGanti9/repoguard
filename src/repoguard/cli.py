"""Command-line interface for RepoGuard."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence

from .checks import findings_as_dicts, inspect_repository


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repoguard",
        description="Check a repository for a few common project files.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="repository directory to inspect (default: current directory)",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="output format (default: text)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit with status 1 if any checklist item is missing",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    root = Path(args.path).expanduser().resolve()
    if not root.is_dir():
        _parser().error(f"{root} is not a directory")

    findings = inspect_repository(root)
    if args.format == "json":
        print(json.dumps({"path": str(root), "findings": findings_as_dicts(findings)}, indent=2))
    else:
        print(f"RepoGuard checklist: {root}")
        for finding in findings:
            detail = finding.message
            if finding.matched_path is not None:
                detail = f"Found {finding.matched_path!r}."
            print(f"[{finding.status.upper():7}] {finding.check}: {detail}")
        passed = sum(finding.status == "pass" for finding in findings)
        print(f"\n{passed}/{len(findings)} checklist items found.")
        print("This checks file presence only; it is not a security audit.")

    return int(args.strict and any(finding.status == "warning" for finding in findings))


if __name__ == "__main__":
    raise SystemExit(main())
