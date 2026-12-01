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
    matched_path: str | None = None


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
        matched_path = next((path for path in paths if is_expected_type(root / path)), None)
        findings.append(
            Finding(
                check=check_id,
                status="pass" if matched_path is not None else "warning",
                message="Found a matching project file or directory." if matched_path is not None else recommendation,
                expected=expected,
                matched_path=matched_path,
            )
        )

    workflows = root / ".github" / "workflows"
    workflow_path = None
    if workflows.is_dir():
        workflow_path = min(
            (
                item.relative_to(root).as_posix()
                for item in workflows.iterdir()
                if item.is_file() and item.suffix.lower() in {".yml", ".yaml"}
            ),
            default=None,
        )
    findings.append(
        Finding(
            check="continuous-integration",
            status="pass" if workflow_path is not None else "warning",
            message=(
                "Found a YAML workflow under .github/workflows/."
                if workflow_path is not None
                else "Add a GitHub Actions workflow to run your project's checks automatically."
            ),
            expected=".github/workflows/*.yml or .yaml",
            matched_path=workflow_path,
        )
    )
    return findings


def findings_as_dicts(findings: Iterable[Finding]) -> list[dict[str, str | None]]:
    """Convert findings to plain dictionaries for JSON output."""

    return [asdict(finding) for finding in findings]
