import pdfplumber
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file using pdfplumber."""
    with pdfplumber.open(pdf_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text.strip()


def extract_entities(text):
    """Extract key entities using simple keyword matching (no spaCy)."""
    text_lower = text.lower()
    entities = {
        "skills": [],
        "experience": [],
        "education": []
    }
    # Basic skill keywords (expand as needed)
    skill_keywords = ["python", "machine learning", "data analysis", "sql", "java", "c++", "javascript", "html", "css",
                      "tensorflow", "pytorch"]
    for skill in skill_keywords:
        if skill in text_lower:
            entities["skills"].append(
                skill.title())  # Changed to title() for proper capitalization (e.g., "Machine Learning")

    # Rough experience extraction (look for "years" or numbers)
    words = text.split()
    for i, word in enumerate(words):
        if "year" in word.lower() and i > 0:
            entities["experience"].append(f"{words[i - 1]} {word}")

    # Education keywords
    edu_keywords = ["university", "college", "bachelor", "master", "phd", "degree"]
    for edu in edu_keywords:
        if edu in text_lower:
            entities["education"].append(edu.title())  # Also title-case for consistency

    return entities


def compute_similarity(job_desc, resume_texts):
    """Compute cosine similarity between job description and resumes using scikit-learn's TF-IDF."""
    vectorizer = TfidfVectorizer(stop_words='english')
    all_texts = [job_desc] + resume_texts
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    return similarities


def process_resumes(resume_folder):
    """Process all PDFs in the folder using os for file handling."""
    resumes = []
    for file in os.listdir(resume_folder):
        if file.endswith(".pdf"):
            pdf_path = os.path.join(resume_folder, file)
            text = extract_text_from_pdf(pdf_path)
            entities = extract_entities(text)
            resumes.append({
                "filename": file,
                "text": text,
                "entities": entities
            })
    return resumes