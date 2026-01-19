from util import process_resumes, compute_similarity
import os


def main():
    resume_folder = "resumes"  # Folder containing PDF resumes
    if not os.path.exists(resume_folder):
        print(f"Error: '{resume_folder}' folder not found. Create it and add PDF resumes.")
        return

    # Hardcoded job description (change this string to your desired job description)
    job_desc = "English"  # <-- Put your job description here

    # Process resumes
    resumes = process_resumes(resume_folder)
    if not resumes:
        print("No PDF resumes found in the folder.")
        return

    # Extract texts for similarity
    resume_texts = [r["text"] for r in resumes]

    # Compute similarities
    similarities = compute_similarity(job_desc, resume_texts)

    # Classify as good/bad (threshold: 0.5 - adjust if needed)
    threshold = 0.5
    classified_resumes = []
    for resume, score in zip(resumes, similarities):
        classification = "Good" if score >= threshold else "Bad"
        classified_resumes.append((resume, score, classification))

    # Sort by score (highest first) and display results
    classified_resumes.sort(key=lambda x: x[1], reverse=True)
    print("\nResume Screening Results (Ranked by Similarity Score):")
    print("-" * 60)
    for i, (resume, score, classification) in enumerate(classified_resumes, 1):
        print(f"{i}. {resume['filename']} - Score: {score:.2f} - Classification: {classification}")
        print(f"   Skills: {', '.join(resume['entities']['skills'][:5])}")  # Show top 5 skills
        print(f"   Experience: {', '.join(resume['entities']['experience'][:3])}")
        print(f"   Education: {', '.join(resume['entities']['education'][:2])}")
        print()


if __name__ == "__main__":
    main()