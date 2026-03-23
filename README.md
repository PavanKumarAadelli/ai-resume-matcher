# 📄 AI Resume Matcher & Semantic Ranker

An intelligent Human Resources tool that leverages **Natural Language Processing (NLP)** to automate the resume screening process. Unlike traditional keyword-based filters, this application uses **Vector Embeddings** to understand the *semantic meaning* of job descriptions and candidate resumes, ensuring the best matches are ranked highest.

![Python](https://img.shields.io/badge/Python-3.9-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Cloud-red?logo=streamlit)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎥 Live Demo

**[https://ai-resume-matcher-555.streamlit.app/]**


<img width="1795" height="680" alt="Screenshot 2026-03-23 183305" src="https://github.com/user-attachments/assets/ef3394e1-2148-4581-a24c-e2e2585e86f2" />



*(No installation required. Upload a Job Description and a few PDF resumes to see the ranking in action.)*

---

## 🚀 Key Features

-   **Semantic Search:** Goes beyond simple keyword matching. It understands that "React" is related to "Frontend Development," even if the exact words aren't present.
-   **PDF Parsing:** Automatically extracts text from uploaded PDF resumes.
-   **Similarity Scoring:** Calculates a percentage match score for each candidate using Cosine Similarity.
-   **Interactive UI:** A clean, drag-and-drop interface built with Streamlit.
-   **Privacy First:** All processing happens in real-time; no data is stored on servers.

---

## 🛠️ Tech Stack & Libraries

-   **Language:** Python 3.9
-   **Web Framework:** Streamlit
-   **NLP Model:** Sentence-Transformers (`all-MiniLM-L6-v2`)
-   **Data Processing:** Pandas, NumPy, PyPDF
-   **Similarity Metric:** Scikit-Learn (Cosine Similarity)

---

## 💡 How It Works (The Logic)

This project solves the "Vocabulary Mismatch Problem."

1.  **Text Extraction:** The app parses text from uploaded PDF resumes.
2.  **Vector Embeddings:** Using the `Sentence-Transformer` model, both the Job Description (JD) and Resumes are converted into high-dimensional vectors (arrays of numbers). These vectors represent the *meaning* of the text.
3.  **Cosine Similarity:** The app calculates the angle between the JD vector and each Resume vector.
    *   A smaller angle (high cosine score) means the resume is very similar to the JD.
    *   A larger angle (low score) means a poor match.
4.  **Ranking:** Resumes are sorted by their similarity score and presented to the user.

---

## ⚙️ Installation & Local Setup

To run this project on your local machine, follow these steps:

### 1. Clone the Repository
```bash
git clone https://github.com/[YourUsername]/ai-resume-matcher.git
cd ai-resume-matcher
```

### 2. Create a Virtual Environment
```bash
conda create -n resume_matcher python=3.9
conda activate resume_matcher
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
ai-resume-matcher/
│
├── app.py               # Main Streamlit application logic
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

---

## 🔮 Future Improvements

-   **Skill Extraction:** Explicitly extract skills (e.g., "Python", "SQL") and highlight them.
-   **Database Integration:** Store resumes in a vector database (like Pinecone or ChromaDB) for large-scale search.
-   **Experience Calculator:** Use Regex/NLP to calculate years of experience from resume dates.

---

## 🤝 Connect with Me

**[PavanKumar Aadelli]**
*   LinkedIn: [https://www.linkedin.com/in/pavan-kumar-aadelli-1998043a0/]
*   GitHub: [https://github.com/PavanKumarAadelli]
