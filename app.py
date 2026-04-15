import streamlit as st
from streamlit_webrtc import webrtc_streamer
from video_processor import VideoProcessor
from rag_pipeline import ask_rag


st.set_page_config(page_title="AI Interview Coach")

st.title("🎯 AI Interview Coach")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Live Feedback")

    ctx = webrtc_streamer(
        key="camera",
        video_processor_factory=VideoProcessor,
        media_stream_constraints={"video": True, "audio": False},
    )

    # ✅ Store processor
    if ctx.video_processor:
        st.session_state["processor"] = ctx.video_processor

with col2:
    st.subheader("Interview Assistant")

    question = st.text_input("Ask a question")

    if st.button("Get Answer"):
        if question:
            with st.spinner("Thinking..."):
                answer = ask_rag(question)
                st.success(answer)

st.markdown("---")
st.subheader("📊 Session Summary")

if "processor" in st.session_state:
    score = st.session_state["processor"].scorer.get_score()
    st.metric("Posture Score", f"{score} / 10")

    if score > 7:
        st.success("Great job! 👍")
    elif score > 4:
        st.warning("Decent, but improve posture.")
    else:
        st.error("Work on your posture!")