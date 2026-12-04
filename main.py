"""Emit the Planet Earth v2.0 Patch Notes competition entry deterministically.

Reads the UTF-8 entry line bundled alongside this script and writes an exact
byte-for-byte copy to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (defaulting
to ``/output``) with world-readable ``0644`` permissions.
"""

from pathlib import Path
import os


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` into ``entry.txt`` inside the resolved output directory."""
    # Resolve relative to this script so invocation from any cwd finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())

    # Ensure the grader can read the output regardless of process umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
