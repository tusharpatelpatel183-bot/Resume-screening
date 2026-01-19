import unittest
import os
from util import extract_text_from_pdf, extract_entities, compute_similarity, process_resumes


class TestResumeScreening(unittest.TestCase):

    def test_extract_entities(self):
        """Test entity extraction from text."""
        sample_text = "I have experience in Python and machine learning. I worked for 5 years at a university."
        entities = extract_entities(sample_text)
        self.assertIn("Python", entities["skills"])
        self.assertIn("Machine Learning", entities["skills"])  # Now matches with title-case
        self.assertIn("5 years", entities["experience"])
        self.assertIn("University", entities["education"])

    def test_compute_similarity(self):
        """Test similarity computation."""
        job_desc = "Python developer"
        resume_texts = ["I know Python and SQL", "I know Java"]
        similarities = compute_similarity(job_desc, resume_texts)
        self.assertGreater(similarities[0], similarities[1])  # First resume should be more similar

    def test_process_resumes(self):
        """Test processing resumes from a folder (requires test_resumes/ with PDFs)."""
        test_folder = "test_resumes"  # Create this folder with sample PDFs for testing
        if os.path.exists(test_folder):
            resumes = process_resumes(test_folder)
            self.assertGreater(len(resumes), 0)  # Should find at least one resume
            self.assertIn("filename", resumes[0])
            self.assertIn("entities", resumes[0])
        else:
            self.skipTest("test_resumes/ folder not found - create it with sample PDFs to run this test")

    def test_full_flow_simulation(self):
        """Simulate the full main.py flow with mock data."""
        # Mock job description
        job_desc = "Python developer with machine learning skills"

        # Mock resumes (simulate what process_resumes would return)
        mock_resumes = [
            {"filename": "resume1.pdf", "text": "Python machine learning experience",
             "entities": {"skills": ["Python"], "experience": ["5 years"], "education": ["University"]}},
            {"filename": "resume2.pdf", "text": "Java and HTML skills",
             "entities": {"skills": ["Java"], "experience": ["2 years"], "education": ["College"]}}
        ]

        # Simulate similarity computation
        resume_texts = [r["text"] for r in mock_resumes]
        similarities = compute_similarity(job_desc, resume_texts)

        # Simulate classification
        threshold = 0.5
        classified = []
        for resume, score in zip(mock_resumes, similarities):
            classification = "Good" if score >= threshold else "Bad"
            classified.append((resume, score, classification))

        # Assertions
        self.assertEqual(len(classified), 2)
        self.assertGreater(classified[0][1], classified[1][1])  # First should have higher score
        self.assertEqual(classified[0][2], "Good")  # Assuming it matches well


if __name__ == "__main__":
    unittest.main()