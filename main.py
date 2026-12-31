import os
import json
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

OUTPUT_DIR = os.getenv("OUTPUT_DIR", "drafts")


def create_video_draft(title: str, description: str, tags: list[str], video_path: str) -> dict:
    """Prepares a structured metadata draft for a YouTube upload."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    draft = {
        "title": title.strip(),
        "description": description.strip(),
        "tags": [tag.strip() for tag in tags if tag.strip()],
        "video_path": video_path,
        "privacy_status": os.getenv("DEFAULT_PRIVACY", "private"),
        "created_at": datetime.utcnow().isoformat() + "Z",
    }

    safe_name = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in title.lower())
    file_path = os.path.join(OUTPUT_DIR, f"{safe_name}.json")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(draft, f, indent=2)

    print(f"Draft saved to: {file_path}")
    return draft


def main():
    print("=== YouTube Automation Workflow ===")
    title = input("Video title: ").strip()
    description = input("Video description: ").strip()
    raw_tags = input("Tags (comma-separated): ")
    video_path = input("Path to video file: ").strip()

    tags = raw_tags.split(",") if raw_tags else []
    create_video_draft(title, description, tags, video_path)


if __name__ == "__main__":
    main()
