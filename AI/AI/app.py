import streamlit as st
import time
import traceback

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better look
st.markdown("""
<style>
    .main-header {
        font-size: 42px !important;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 10px;
    }
    .sub-header {
        font-size: 18px;
        color: #555;
        text-align: center;
        margin-bottom: 30px;
    }
    .stProgress > div > div > div > div {
        background-color: #1E88E5;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/robot-2.png", width=80)
    st.title("AI Resume Analyzer")
    st.markdown("Powered by **Grok AI**")
    
    st.divider()
    st.markdown("### How it works")
    st.markdown("1. Resume PDF upload பண்ணுங்க\n2. Grok AI analyze பண்ணும்\n3. Professional feedback கிடைக்கும்")
    
    st.divider()
    st.caption("Made with ❤️ using Streamlit + Grok")

# Main Title
st.markdown('<h1 class="main-header">🤖 AI Resume Analyzer</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Get Instant Professional Feedback on Your Resume</p>', unsafe_allow_html=True)

# File Uploader with better design
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    uploaded_file = st.file_uploader(
        "📄 Upload Your Resume (PDF)", 
        type=["pdf"],
        help="Maximum 200MB • Only PDF files supported"
    )

if uploaded_file:
    st.success(f"✅ File Uploaded Successfully: **{uploaded_file.name}** ({uploaded_file.size/1024:.1f} KB)")
    
    try:
        from resume_analyzer import extract_text_from_pdf, analyze_resume
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.info("📄 Extracting text from PDF...")
        progress_bar.progress(25)
        time.sleep(0.6)
        
        resume_text = extract_text_from_pdf(uploaded_file)
        
        progress_bar.progress(50)
        status_text.info("🧠 Analyzing with Grok AI...")
        time.sleep(0.6)
        
        progress_bar.progress(75)
        analysis = analyze_resume(resume_text)
        
        progress_bar.progress(100)
        status_text.success("🎉 Analysis Completed!")
        time.sleep(0.8)
        
        # Results Section
        if "error" in analysis:
            st.error(analysis["error"])
        else:
            # Score Card
            st.markdown("### Overall Score")
            score = analysis.get("overall_score", 0)
            col_a, col_b, col_c = st.columns([1, 2, 1])
            
            with col_b:
                st.metric(
                    label="",
                    value=f"{score}/100",
                    delta="Excellent" if score >= 80 else "Good" if score >= 65 else "Needs Improvement"
                )
            
            # Summary
            st.subheader("📋 Professional Summary")
            st.info(analysis.get("profile_summary", ""))
            
            # Two Column Layout
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("💪 Key Strengths")
                for s in analysis.get("key_strengths", []):
                    st.success(f"✔ {s}")
                
                st.subheader("🎯 Recommended Job Roles")
                for job in analysis.get("job_suggestions", []):
                    st.write(f"→ {job}")
            
            with col2:
                st.subheader("🔧 Areas for Improvement")
                for w in analysis.get("areas_for_improvement", []):
                    st.warning(f"⚠ {w}")
                
                st.subheader("❌ Missing / Recommended")
                for m in analysis.get("missing_skills_or_sections", []):
                    st.error(f"✘ {m}")
            
            # Suggestions
            st.subheader("🚀 Suggestions to Improve Your Resume")
            for sug in analysis.get("suggestions_to_improve", []):
                st.info(f"💡 {sug}")
            
            # Raw JSON
            with st.expander("🔍 View Full AI Response (JSON)"):
                st.json(analysis)
                
    except Exception as e:
        st.error("Something went wrong during analysis")
        st.code(traceback.format_exc())

else:
    st.info("👆 Upload your resume to get started")

st.caption("Built with Streamlit + Grok AI • Made in India 🇮🇳")