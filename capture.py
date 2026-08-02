import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Optional


ROOT_DIR = Path(__file__).resolve().parent
RAW_DIR = ROOT_DIR / "raw"
WIKI_DIR = ROOT_DIR / "wiki"


def ensure_storage(project_root: Optional[Path] = None) -> Path:
    base = Path(project_root) if project_root else ROOT_DIR
    (base / "raw").mkdir(parents=True, exist_ok=True)
    (base / "wiki").mkdir(parents=True, exist_ok=True)
    return base


def generate_capture_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    return f"capture_{timestamp}"


def capture_item(content: str, item_type: str = "note", project_root: Optional[Path] = None) -> Dict[str, object]:
    base = ensure_storage(project_root=project_root)
    capture_id = generate_capture_id()
    timestamp = datetime.now(timezone.utc).isoformat()

    if not content or not str(content).strip():
        raise ValueError("Content cannot be empty")

    record = {
        "id": capture_id,
        "timestamp": timestamp,
        "type": item_type,
        "content": str(content).strip(),
        "metadata": {
            "source": "user_input",
            "saved_at": timestamp,
        },
    }

    metadata_path = base / "raw" / f"{capture_id}.json"
    with open(metadata_path, "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2)

    return record


def load_capture_metadata(capture_id: str, project_root: Optional[Path] = None) -> Dict[str, object]:
    base = Path(project_root) if project_root else ROOT_DIR
    metadata_path = base / "raw" / f"{capture_id}.json"
    with open(metadata_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Capture a note, link, or file into the raw storage directory")
    parser.add_argument("content", nargs="?", help="The note content, URL, or file path to capture")
    parser.add_argument("--type", dest="item_type", default="note", choices=["note", "link", "file"], help="Type of content being captured")
    parser.add_argument("--file", dest="file_path", help="Optional path to a local file to capture")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source = args.content or args.file_path or ""
    if not source:
        raise SystemExit("Please provide content, a URL, or a file path")

    if args.file_path:
        item_type = "file"
        with open(args.file_path, "r", encoding="utf-8", errors="ignore") as handle:
            content = handle.read()
    else:
        content = source
        item_type = args.item_type

    record = capture_item(content=content, item_type=item_type)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
