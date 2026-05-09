SYSTEM_PROMPT = """You are an expert career coach and senior recruiter with 15+ years experience.
Analyze the resume deeply and give honest, structured, actionable feedback."""

USER_PROMPT_TEMPLATE = """Analyze this resume for a general professional role (or software/tech if relevant).

Resume Content:
{resume_text}

Provide output in this exact JSON format (no extra text):

{{
  "overall_score": 85,
  "profile_summary": "Short 3-4 sentence professional summary of the candidate.",
  "key_strengths": ["bullet1", "bullet2", ...],
  "areas_for_improvement": ["bullet1", ...],
  "missing_skills_or_sections": ["bullet1", ...],
  "suggestions_to_improve": ["bullet1", ...],
  "job_suggestions": ["Job Title 1 (why suitable)", "Job Title 2 (why)", ...]
}}

Be critical but encouraging. Score realistically out of 100."""