"""Load the training text: the source code of the Splitpea project."""

import hashlib
from pathlib import Path

SOURCE_DIR = Path(__file__).resolve().parents[1] / "shared" / "splitpea" / "src" / "splitpea"
EXPECTED_SHA256 = "565ac43cd275cfe0278e4ebec57fb6a2d6b03a91eda84d241c12847778fa679e"


def load_corpus() -> str:
    """Read every Python file in the project, in a fixed order, as one string."""
    files = sorted(SOURCE_DIR.glob("*.py"))
    return "\n".join(path.read_text(encoding="utf-8") for path in files)


def corpus_is_unchanged(text: str) -> bool:
    """True when the text is byte-for-byte the one the videos were recorded with."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest() == EXPECTED_SHA256
