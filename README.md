# LectureVault

LectureVault processes a YouTube lecture transcript with Gemini and shows the study summary in Streamlit. The Dashboard page also includes **Ask this lecture**, which retrieves transcript passages for the currently processed video and answers from those passages only.

## Run locally

Put `GEMINI_API_KEY` in `.env` (or configure it in Streamlit secrets), then run:

```powershell
python -m pip install -r requirements.txt
streamlit run DASHBOARD.py
```

Run the tests with:

```powershell
python -m pytest
```

Set `LECTURE_RAG_TOP_K` in the environment to change the number of retrieved chunks; the default is 4.

## Manual RAG evaluation

Fill `eval/questions_template.json` with 15–20 questions. Keep the same video ID for questions about the same lecture. Run `python eval/run_eval.py`; the script prints the retrieved timestamps, answer, and whether the model declined. Review each answer manually and fill in the results table.

| # | Question | Retrieval hit | Correct | Declined correctly | Notes |
|---|---|---|---|---|---|
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |
| 5 |  |  |  |  |  |

## Limitations

- The vector store lives only in the current Streamlit session. Reprocessing after a session reset causes embeddings to be generated again.
- Retrieval uses cosine similarity over a single lecture's chunks and may miss facts split across distant transcript segments.
- Answers can still be incomplete or incorrect even when constrained to retrieved text; manually review important results.
- Transcript availability and language coverage depend on YouTube. The existing Hindi/English transcript selection behavior is retained.
- Gemini access requires a working API key and can be rate limited.
