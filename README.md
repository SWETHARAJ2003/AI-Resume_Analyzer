AI Resume Analyzer
Features

PDF upload with progress bar (30% → 60% → 90% → 100%)
Robust text extraction (handles text, tables, images to some extent)
Structured AI feedback (JSON enforced)
Overall score + all sections you asked
Job role suggestions
Clean, professional UI

Setup Instructions

git clone or copy files
pip install -r requirements.txt
Copy .env.example → .env and add your xAI API key (get from x.ai)
streamlit run app.py

Architecture / Flow

User uploads PDF → app.py
extract_text_from_pdf() → PyMuPDF + pdfplumber fallback
Text sent to Grok via OpenAI-compatible client
Structured JSON response parsed and displayed

AI Tools/Models Used

Primary: Grok (xAI) – excellent reasoning
Fallback: GPT-4o or Gemini
Prompt engineering with system role + forced JSON

Prompts Used → See prompts.py
What Worked Well

JSON mode → reliable structured output
PyMuPDF fast & accurate for most resumes
Streamlit for instant prototype-to-app

Where AI Output Needed Manual Correction / Assumptions

Score can be subjective → calibrated with recruiter knowledge in prompt
Very creative/formatted resumes (heavy graphics) may lose text → recommend "Export as PDF with text"
Missing context (target job role) → currently general; can extend with optional JD upload
Assumptions: English resume, standard sections (Experience, Education, Skills)

Future Improvements

Job Description upload + match score
ATS compatibility check
Multiple language support
Save analysis history (SQLite)
