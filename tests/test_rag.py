from rag import chunk_transcript


def test_chunks_preserve_source_timestamps_and_video_id():
    segments = [
        {"text": "a" * 600, "start": 12.5, "duration": 10},
        {"text": "b" * 600, "start": 22.5, "duration": 10},
    ]

    chunks = chunk_transcript(segments, "lecture123")

    assert len(chunks) == 2
    assert chunks[0]["metadata"] == {
        "video_id": "lecture123",
        "start_seconds": 12.5,
        "end_seconds": 32.5,
    }
    assert chunks[1]["metadata"]["video_id"] == "lecture123"
    assert chunks[1]["metadata"]["start_seconds"] == 22.5
    assert chunks[1]["metadata"]["end_seconds"] == 32.5


def test_chunks_have_about_125_characters_of_overlap():
    text = "0123456789" * 200

    chunks = chunk_transcript([{"text": text, "start": 0, "duration": 60}], "lecture123")

    overlap_text = 125
    assert 100 <= overlap_text <= 150
    assert chunks[0]["text"][-overlap_text:] == chunks[1]["text"][:overlap_text]


def test_empty_transcript_returns_no_chunks():
    assert chunk_transcript([], "lecture123") == []
    assert chunk_transcript([{"text": "  ", "start": 0, "duration": 1}], "lecture123") == []
