# 📚 LectureVault

**Turn YouTube lectures into structured study notes and revisit the moments that matter.**

LectureVault is a Streamlit study app that extracts Hindi or English transcripts, summarizes lectures with Gemini, and organizes notes in a revision library. Ask questions about a processed lecture and jump back to the relevant timestamps.

## Screenshots

| Dashboard | Lecture notes |
|---|---|
| ![Dashboard](screenshots/home.png.png) | ![Lecture notes](screenshots/lecture.png.png) |

### Revision library

![Revision library](screenshots/revision.png.png)

## Features

- **Lecture summaries** — Extract a YouTube transcript and generate a subject, chapter, topic, key points, and next topic.
- **Revision library** — Browse saved notes by subject and chapter.
- **Ask this lecture** — Retrieve relevant passages and ask Gemini for an answer grounded in the transcript.
- **Timestamp links** — Open the original video at the start of a retrieved passage.
- **Session caching** — Reuse a lecture’s embeddings during the current Streamlit session.

## How it works

1. Paste a YouTube URL and analyze the lecture.
2. The app fetches the transcript and generates a study summary.
3. When you ask a question, the app splits the transcript into overlapping timestamped chunks and embeds them with Gemini.
4. It retrieves the closest chunks, sends them to Gemini for an answer, and displays links built from the chunks’ timestamps.

## Run locally

### 1. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 2. Add your Gemini API key

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_key_here
```

Keep this file out of GitHub. On Streamlit Community Cloud, add `GEMINI_API_KEY` in the app’s Secrets settings.

### 3. Start the app

```powershell
streamlit run DASHBOARD.py
```

## Project structure

```text
LectureVault/
├── DASHBOARD.py              # Dashboard and lecture questions
├── VAULT.py                  # Transcript fetching and summarization
├── rag.py                    # Chunking, retrieval, and answers
├── ui_style.py               # Shared page styling
├── pages/REVISION.py          # Revision library
├── history.json              # Saved study summaries
├── eval/                     # Manual evaluation
├── tests/                    # Chunking tests
└── requirements.txt          # Python dependencies
```

## Tests and evaluation

Run the chunking tests with `python -m pytest`.

For manual evaluation, fill in `eval/questions_template.json` with questions and expected notes, then run

```powershell
python eval/run_eval.py
```

The runner prints retrieved timestamps, answers, and whether the model declined. Record your observations below.

| Question | Retrieval hit | Correct | Declined correctly | Notes |
|---|---|---|---|---|
| | | | | |
| | | | | |

## Limitations

- Transcript availability depends on YouTube. The app requests Hindi and English transcripts.
- Embeddings live in session memory and are regenerated after a session reset.
- Retrieval and generated answers can miss information. Check the linked passages when accuracy matters.
- Gemini requires an API key and is subject to rate limits.
