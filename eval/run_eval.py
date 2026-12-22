"""Print retrieval and answer results for the manually curated RAG questions."""

import json
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

from VAULT import fetch_transcript_segments  # noqa: E402
from rag import ask_lecture, format_timestamp, is_declined  # noqa: E402


def run_eval(questions_path: Path = ROOT / "eval" / "questions_template.json") -> None:
    questions = json.loads(questions_path.read_text(encoding="utf-8"))
    transcripts, indexes = {}, {}

    for index, item in enumerate(questions, start=1):
        video_id = item["video_id"]
        if video_id == "REPLACE_WITH_YOUTUBE_VIDEO_ID":
            print(f"[{index}] Fill in video_id before running this example.")
            continue
        if video_id not in transcripts:
            transcripts[video_id] = fetch_transcript_segments(video_id)

        answer, chunks = ask_lecture(
            video_id, transcripts[video_id], item["question"], indexes
        )
        timestamps = ", ".join(
            f"{format_timestamp(chunk['metadata']['start_seconds'])}"
            for chunk in chunks
        ) or "none"
        print(f"\n[{index}] {item['question']}")
        print(f"Retrieved timestamps: {timestamps}")
        print(f"Answer: {answer}")
        print(f"Declined: {'yes' if is_declined(answer) else 'no'}")
        print(f"Expected answerable: {item['answerable']}")


if __name__ == "__main__":
    run_eval(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "eval" / "questions_template.json")
