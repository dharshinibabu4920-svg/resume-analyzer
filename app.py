import streamlit as st
from google import genai
from pypdf import PdfReader

st.title("Resume Analyzer")
st.caption("Phone, email, address remove panni upload pannunga. "
           "Text Google AI-ku pogum.")

pdf = st.file_uploader("Resume (PDF)", type="pdf")
job = st.text_area("Job description")

if st.button("Analyze") and pdf and job:
    resume = "".join(p.extract_text() or "" for p in PdfReader(pdf).pages)
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    prompt = f"""Compare this resume with the job.
Give: missing skills, weak points, 3 improvements.
Resume: {resume}
Job: {job}"""
    try:
        r = client.models.generate_content(
            model="gemini-3.5-flash-lite", contents=prompt)
        st.write(r.text)
    except Exception as e:
        st.error(f"Error: {e}")
