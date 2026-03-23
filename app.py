import streamlit as st
import os
from pypdf import PdfReader
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="AI Resume Matcher", layout="wide")
st.title("📄 AI Resume Matcher & Ranker")
st.write("Upload a Job Description and Resumes (PDF). The AI will rank the best candidates.")

# 2. LOAD THE AI MODEL
# We use 'all-MiniLM-L6-v2'. It converts text into meaningful number lists (vectors).
# @st.cache_resource ensures we only load the model once, not every time a button is clicked.
@st.cache_resource
def load_model():
    # This will download the model automatically the first time you run it (approx 90MB)
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# 3. HELPER FUNCTION TO EXTRACT TEXT FROM PDF
def extract_text_from_pdf(pdf_file):
    text = ""
    try:
        reader = PdfReader(pdf_file)
        for page in reader.pages:
            text += page.extract_text() + " "
    except Exception as e:
        st.error(f"Error reading {pdf_file.name}: {e}")
    return text

# 4. MAIN LOGIC
# Create two columns layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Job Description")
    jd_input = st.text_area("Paste the Job Description here...", height=200)
    
with col2:
    st.subheader("Resumes")
    uploaded_files = st.file_uploader("Upload PDF Resumes", type="pdf", accept_multiple_files=True)

if st.button("Rank Resumes"):
    if not jd_input:
        st.warning("Please paste a Job Description.")
    elif not uploaded_files:
        st.warning("Please upload at least one resume.")
    else:
        with st.spinner("Analyzing Resumes..."):
            # Step A: Process JD
            # Convert JD to vector
            jd_embedding = model.encode([jd_input])

            # Step B: Process Resumes
            results = []
            for file in uploaded_files:
                # Extract text
                resume_text = extract_text_from_pdf(file)
                
                # Skip if text is empty
                if len(resume_text.strip()) == 0:
                    continue

                # Convert Resume to vector
                resume_embedding = model.encode([resume_text])

                # Step C: Calculate Similarity
                # Cosine Similarity gives a score between 0 (no match) and 1 (perfect match)
                score = cosine_similarity(jd_embedding, resume_embedding)[0][0]

                # Save result
                results.append({
                    "Resume Name": file.name,
                    "Similarity Score": round(score * 100, 2), # Convert to percentage
                    "Matched Text": resume_text[:200] + "..." # Show preview
                })

            # Step D: Display Results
            if results:
                # Sort by Score (Highest first)
                df = pd.DataFrame(results)
                df = df.sort_values(by="Similarity Score", ascending=False)

                st.subheader("🏆 Ranking Results")
                st.dataframe(df, use_container_width=True)
                
                st.success("Analysis Complete!")
            else:
                st.error("Could not read any text from the uploaded PDFs.")