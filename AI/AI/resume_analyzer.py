# resume_analyzer.py
import PyPDF2
import re

def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF"""
    try:
        text = ""
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        return f"PDF Extraction Error: {str(e)}"


def analyze_resume(resume_text):
    """Simple but Dynamic Resume Analyzer"""
    if not resume_text or len(resume_text.strip()) < 50:
        return {"error": "Could not extract enough text from the resume."}

    text_lower = resume_text.lower()

    # Simple keyword based analysis
    strengths = []
    missing = []
    suggestions = []

    # Check for common skills
    skills = {
        "python": "Python",
        "java": "Java",
        "javascript": "JavaScript",
        "sql": "SQL",
        "react": "React",
        "aws": "AWS",
        "machine learning": "Machine Learning",
        "data analysis": "Data Analysis"
    }

    found_skills = [skill for key, skill in skills.items() if key in text_lower]

    if found_skills:
        strengths.extend(found_skills[:5])
    else:
        strengths.append("Technical Skills")

    # Experience check
    if any(word in text_lower for word in ["experience", "worked", "intern", "project"]):
        strengths.append("Relevant Experience")
    else:
        missing.append("Clear Work Experience section")

    # Education check
    if any(word in text_lower for word in ["bachelor", "master", "degree", "university", "college"]):
        strengths.append("Education Details")
    else:
        missing.append("Education Details")

    # Dynamic Score
    score = min(85, 45 + len(found_skills) * 8 + (10 if "experience" in text_lower else 0))

    return {
        "overall_score": round(score),
        "profile_summary": resume_text[:300] + "..." if len(resume_text) > 300 else resume_text,
        "key_strengths": strengths[:6],
        "areas_for_improvement": [
            "Quantify your achievements (e.g., Increased sales by 40%)",
            "Add more specific project details",
            "Improve formatting and layout"
        ],
        "missing_skills_or_sections": missing + ["LinkedIn / GitHub Profile", "Certifications (if any)"],
        "suggestions_to_improve": [
            "Use action verbs (Led, Developed, Optimized)",
            "Keep resume to maximum 2 pages",
            "Add measurable results to bullet points"
        ],
        "job_suggestions": ["Software Developer", "Python Developer", "Backend Engineer", "Full Stack Developer"]
    }