from src.config import DATA

def search_knowledge_base(error_code: str) -> list[dict]:
    """Return [{"document_id": str, "text": str}] for articles whose
    "error_codes:" line contains error_code. If none match, return KB-005.
    Hint: (DATA / "knowledge_base").glob("*.md"); the ID is path.name[:6]."""
    results = []
    folder = DATA / "knowledge_base"

    for path in sorted(folder.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.startswith("error_codes:") and error_code in line:
                results.append({"document_id": path.name[:6], "text": text})


    if not results:
        path = next(folder.glob("KB-005*.md"))
        results.append({"document_id": path.name[:6], "text": path.read_text(encoding="utf-8")})

    return results