def get_resume_review_prompt(resume_text, job_description):
    prompt = f"""
You are an expert ATS (Applicant Tracking System) Resume Reviewer.

Your task is to compare the candidate's resume with the given job description.

Resume:
{resume_text}

Job Description:
{job_description}

Analyze the resume and provide:

1. ATS Match Score (0-100)
2. Summary of the Resume
3. Matching Skills
4. Missing Skills
5. Strengths
6. Weaknesses
7. Suggestions for Improvement
8. Final Recommendation

Return your answer in a clear and well-formatted manner.
"""
    return prompt