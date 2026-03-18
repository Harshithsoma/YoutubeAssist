import streamlit as st
import langchain_helper as lch
import textwrap

st.title("YouTube Assistant")

with st.sidebar:
    with st.form(key='my_form'):
        youtube_url = st.text_area(
            label="Enter YouTube video URL",
            max_chars=100
        )

        query = st.text_area(
            label="Ask a question about the video",
            max_chars=200,
            key="query"
        )

        submit_button = st.form_submit_button(label='Submit')


if submit_button:

    if not youtube_url or not query:
        st.warning("Please enter both YouTube URL and a question.")
        st.stop()

    with st.spinner("Processing video and generating answer..."):
        db = lch.load_youtube_video(youtube_url)
        response, docs = lch.get_response_from_query(db, query)
    st.subheader("Answer:")
    
    try:
        st.text(textwrap.fill(response.content, width=85))
    except:
        st.text(textwrap.fill(str(response), width=85))