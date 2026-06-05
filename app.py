import streamlit as st
import pandas as pd
import io

from utils.transcription import transcribe_audio
from utils.summarizer import generate_summary
from utils.action_items import extract_action_items

st.title("AI Meeting Assistant")

uploaded_file = st.file_uploader(
    "Upload Meeting Audio",
    type=["mp3", "wav", "m4a"]
)

if uploaded_file is not None:

    st.audio(uploaded_file)

    if st.button("Transcribe Audio"):

        with st.spinner("Transcribing..."):
            transcript = transcribe_audio(uploaded_file)

        st.session_state["transcript"] = transcript

# Show transcript if available
if "transcript" in st.session_state:

    transcript = st.session_state["transcript"]

    st.subheader("Transcript")
    st.text_area("Meeting Text", transcript, height=250)

    if st.button("Generate Summary"):

        with st.spinner("Generating AI Summary..."):
            summary = generate_summary(transcript)

        st.session_state["summary"] = summary

# Show summary if available
if "summary" in st.session_state:

    st.subheader("AI Summary")
    st.write(st.session_state["summary"])

    if st.button("Extract Action Items"):

        with st.spinner("Extracting tasks..."):
            actions = extract_action_items(
                st.session_state["transcript"]
            )

        st.session_state["actions"] = actions

# Show action items if available
if "actions" in st.session_state:

    actions = st.session_state["actions"]

    if actions:

        df = pd.DataFrame(actions)

        st.subheader("Action Items")
        st.dataframe(df)
        excel_buffer = io.BytesIO()

    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)

    st.download_button(
    label="Download Action Items Excel",
    data=excel_buffer.getvalue(),
    file_name="action_items.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

else:
    st.warning("No action items found")