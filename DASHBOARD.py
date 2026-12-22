import streamlit as st
import os
import json
from VAULT import analyze_video
from ui_style import apply_app_style
from rag import (
    DEFAULT_TOP_K,
    ask_lecture,
    format_timestamp,
    is_rate_limit_error,
    timestamp_url,
)

st.set_page_config(page_title="LectureVault", page_icon="📚", layout="centered")
apply_app_style()

st.title("📚 LectureVault")
st.caption("A quieter place to study your lectures, one idea at a time.")

with open("history.json", "r") as file:
    history = json.load(file)

st.header("Your study dashboard")
metric_columns = st.columns(2)
metric_columns[0].metric("Lectures in your vault", len(history))
metric_columns[1].metric("Last studied", history[-1]["title"] if history else "Nothing yet")

with st.container(border=True):
    st.subheader("Add a lecture")
    st.caption("Paste a YouTube link to build a focused study summary.")
    url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=…")
    if st.button("✨ Analyze lecture", type="primary"):
        try:
            with st.spinner("Analyzing lecture..."):
                result = analyze_video(url)
                st.session_state.active_lecture = result
            st.success("Lecture added to your vault.")
        except Exception as e:
            st.error(str(e))


def render_active_lecture():
    """Show the processed lecture and its per-video Ask this lecture panel."""
    lecture = st.session_state.get("active_lecture")
    if not lecture:
        return

    st.divider()
    with st.container(border=True):
        st.header(lecture["title"])
        detail_columns = st.columns(3)
        for column, (label, key) in zip(
            detail_columns,
            (("Subject", "subject"), ("Chapter", "chapter"), ("Topic", "topic")),
        ):
            column.caption(label.upper())
            column.write(lecture.get(key, "—"))
        st.subheader("Key points")
        for point in lecture.get("key_points", []):
            st.markdown(f"- {point}")
        st.markdown(f"**Next topic:** {lecture.get('next_topic', '—')}")

        st.divider()
        st.subheader("Ask this lecture")
        st.caption("Answers are grounded in the transcript, with links back to the moment.")
        question = st.text_input("Your question", placeholder="What were the three main causes?", key=f"rag-question-{lecture['video_id']}")
        if st.button("Ask question", key=f"rag-ask-{lecture['video_id']}", type="primary"):
            if not question.strip():
                st.info("Enter a question first.")
                return
            try:
                video_id = lecture["video_id"]
                with st.spinner("Searching the transcript..."):
                    top_k = int(os.getenv("LECTURE_RAG_TOP_K", str(DEFAULT_TOP_K)))
                    answer, sources = ask_lecture(
                        video_id,
                        lecture.get("_transcript_segments", []),
                        question.strip(),
                        st.session_state.setdefault("lecture_rag_indexes", {}),
                        top_k,
                    )
                st.markdown(answer)
                citations = []
                seen = set()
                for source in sources:
                    metadata = source["metadata"]
                    seconds = metadata["start_seconds"]
                    if seconds in seen:
                        continue
                    seen.add(seconds)
                    label = format_timestamp(seconds)
                    citations.append(f"[{label}]({timestamp_url(video_id, seconds)})")
                if citations:
                    st.markdown("**Citations:** " + " · ".join(citations))
                with st.expander("Sources"):
                    for index, source in enumerate(sources, start=1):
                        metadata = source["metadata"]
                        label = f"{format_timestamp(metadata['start_seconds'])}–{format_timestamp(metadata['end_seconds'])}"
                        st.markdown(f"**Source {index}:** [{label}]({timestamp_url(video_id, metadata['start_seconds'])})")
                        st.write(source["text"])
            except Exception as error:
                if is_rate_limit_error(error):
                    st.warning("Gemini is receiving too many requests right now. Please wait a moment and try again.")
                else:
                    st.error(f"Couldn't answer from this transcript: {error}")


render_active_lecture()
