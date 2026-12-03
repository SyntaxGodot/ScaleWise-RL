
from pathlib import Path

ROOT = Path(
    r"C:\Users\nidha\Desktop\github repository\ScaleWise-RL\src\cloudrl"
)

directories = [
    ".github/workflows",
    ".github/ISSUE_TEMPLATE",
]

files = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "pyproject.toml",
    "uv.lock",
    "Makefile",
    ".pre-commit-config.yaml",
    ".editorconfig",
    ".gitignore",
    ".gitattributes",
    ".dockerignore",
    ".env.example",
    "mkdocs.yml",
    "docker-compose.yml",
    "docker-compose.observability.yml",
    "docker-compose.gpu.yml",

    ".github/workflows/ci.yml",
    ".github/workflows/integration.yml",
    ".github/workflows/benchmark.yml",
    ".github/workflows/docs.yml",
    ".github/workflows/docker.yml",
    ".github/workflows/security.yml",
    ".github/workflows/release.yml",

    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/rfc.yml",

    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/CODEOWNERS",
    ".github/dependabot.yml",
    ".github/FUNDING.yml",
]

# Create directories
for directory in directories:
    (ROOT / directory).mkdir(parents=True, exist_ok=True)

# Create empty files without overwriting existing files
for file in files:
    path = ROOT / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=True)

print(f"Architecture created successfully: {ROOT}")
print(f"Directories: {len(directories)}")
print(f"Files: {len(files)}")
