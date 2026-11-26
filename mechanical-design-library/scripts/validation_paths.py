"""Resolve portable references used by the saved validation records."""
import json
import os
from hashlib import sha256
from pathlib import Path


LIBRARY = Path(__file__).resolve().parents[1]
REPOSITORY = LIBRARY.parent
GUIDE_ROOT = "${GUIDE_PROJECT_ROOT}"
SKILLS_ROOT = "${CODEX_SKILLS_DIR}"
REPO_LINK_ROOT = "${REPO_ROOT}"


def resolve_path(reference, *, required=False):
    for token in (GUIDE_ROOT, SKILLS_ROOT):
        if reference == token or reference.startswith(token + "/"):
            variable = token[2:-1]
            value = os.environ.get(variable)
            if value:
                return Path(value).resolve() / reference[len(token):].lstrip("/")
            if required:
                raise ValueError(f"Set {variable} to locate {reference}.")
            return None
    return REPOSITORY / reference


def portable_path(path):
    path = path.resolve()
    if path.is_relative_to(REPOSITORY):
        return path.relative_to(REPOSITORY).as_posix()
    for token in (GUIDE_ROOT, SKILLS_ROOT):
        root = resolve_path(token)
        if root is not None and path.is_relative_to(root):
            return f"{token}/{path.relative_to(root).as_posix()}"
    raise ValueError(f"Path is outside the configured roots: {path}")


def expand_recorded_links(text):
    root = Path(os.environ.get("GUIDANCE_RECORDED_REPO", REPOSITORY)).as_posix()
    return text.replace(REPO_LINK_ROOT, root)


def publication_checksums():
    record = LIBRARY / "validation/reference-revision.json"
    return json.loads(record.read_text(encoding="utf8")).get("publication_files", {})


def verify_hashes(records, *, publication=None, required=False):
    verified = 0
    for reference, expected in records.items():
        path = resolve_path(reference, required=required)
        if path is None:
            continue
        clean = publication.get(reference) if publication else None
        if clean and clean["before"] == expected:
            expected = clean["after"]
        assert sha256(path.read_bytes()).hexdigest() == expected, reference
        verified += 1
    return verified
