import streamlit as st
from utils.pdf_reader import extract_text_from_pdf
from utils.prompt import get_resume_review_prompt
from utils.llm import review_resume

st.set_page_config(page_title="AI Resume Reviewer", page_icon="📄")

st.title("📄 AI Resume Reviewer")

# Job Description
st.subheader("Job Description")

job_description = st.text_area(
    "Paste the Job Description",
    height=250,
    placeholder="Paste the complete job description here..."
)

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# Process only when both JD and Resume are available
if uploaded_file is not None and job_description:

    # Extract resume text
    resume_text = extract_text_from_pdf(uploaded_file)

    st.success("Resume uploaded successfully!")

    # Show extracted text (optional)
    with st.expander("View Extracted Resume Text"):
        st.write(resume_text)

    # Button to start AI review
    if st.button("Review Resume"):

        with st.spinner("Analyzing your resume..."):

            # Create prompt
            prompt = get_resume_review_prompt(
                resume_text,
                job_description
            )

            # Get AI response
            result = review_resume(prompt)

        st.subheader("📊 AI Resume Review")
        st.markdown(result)