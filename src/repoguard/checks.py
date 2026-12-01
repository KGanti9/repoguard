"""File-presence checks used by the RepoGuard command-line interface."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    """One checklist result."""

    check: str
    status: str
    message: str
    expected: str


def inspect_repository(root: Path) -> list[Finding]:
    """Return basic repository checklist findings without changing any files."""

    checks = (
        (
            "readme",
            ("README.md",),
            "Add a root README.md explaining the project and how to use it.",
            "README.md",
        ),
        (
            "license",
            ("LICENSE", "LICENSE.md"),
            "Add a license file so people can understand how they may use the project.",
            "LICENSE or LICENSE.md",
        ),
        (
            "ignore-rules",
            (".gitignore",),
            "Add a .gitignore for generated files and local-only configuration.",
            ".gitignore",
        ),
        (
            "contributing",
            ("CONTRIBUTING.md", ".github/CONTRIBUTING.md"),
            "Add contribution instructions describing how to propose and review changes.",
            "CONTRIBUTING.md or .github/CONTRIBUTING.md",
        ),
        (
            "security-policy",
            ("SECURITY.md", ".github/SECURITY.md"),
            "Explain how users should privately report a security issue.",
            "SECURITY.md or .github/SECURITY.md",
        ),
        (
            "tests",
            ("tests", "test", "spec"),
            "Add automated checks for the behavior your project depends on.",
            "tests/, test/, or spec/",
        ),
    )

    findings = []
    for check_id, paths, recommendation, expected in checks:
        is_expected_type = Path.is_dir if check_id == "tests" else Path.is_file
        found = any(is_expected_type(root / path) for path in paths)
        findings.append(
            Finding(
                check=check_id,
                status="pass" if found else "warning",
                message="Found a matching project file or directory." if found else recommendation,
                expected=expected,
            )
        )

    workflows = root / ".github" / "workflows"
    workflow_found = workflows.is_dir() and any(
        item.is_file() and item.suffix.lower() in {".yml", ".yaml"}
        for item in workflows.iterdir()
    )
    findings.append(
        Finding(
            check="continuous-integration",
            status="pass" if workflow_found else "warning",
            message=(
                "Found a YAML workflow under .github/workflows/."
                if workflow_found
                else "Add a GitHub Actions workflow to run your project's checks automatically."
            ),
            expected=".github/workflows/*.yml or .yaml",
        )
    )
    return findings


def findings_as_dicts(findings: Iterable[Finding]) -> list[dict[str, str]]:
    """Convert findings to plain dictionaries for JSON output."""

    return [asdict(finding) for finding in findings]
