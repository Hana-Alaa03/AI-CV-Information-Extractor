import streamlit as st
import hashlib
import html
import json
import os
from pathlib import Path
from textwrap import dedent

import requests
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="CV Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)
# =====================================================
# CSS
# =====================================================
CSS_PATH = Path(__file__).resolve().parent / "styles" / "style.css"
st.markdown(
    f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>",
    unsafe_allow_html=True
)
# =====================================================
# HELPER FUNCTIONS
# =====================================================
def safe(value):
    if value is None or value == "":
        return "Not provided"
    return html.escape(str(value))

def is_valid_extracted_data(data):
    if not isinstance(data, dict):
        return False
    for key in ("education", "experience", "skills"):
        if (
            key in data
            and data[key] is not None
            and not isinstance(data[key], list)
        ):
            return False
    for key in ("education", "experience"):
        if any(
            not isinstance(item, dict)
            for item in data.get(key) or []
        ):
            return False
    return True

def show_education(items):
    if not items:
        st.html('<div class="empty-state">No education information found.</div>')
        return
    for item in items:
        st.html(dedent(f"""
        <div class="record">
            <div class="record-title">
                {safe(item.get("degree"))}
            </div>
            <div class="record-subtitle">
                {safe(item.get("institution"))}
            </div>
            <span class="record-date">
                {safe(item.get("year"))}
            </span>
        </div>
        """))

def show_experience(items):
    if not items:
        st.html('<div class="empty-state">No experience information found.</div>')
        return
    for item in items:
        st.html(dedent(f"""
        <div class="record">
            <div class="record-title">
                {safe(item.get("role"))}
            </div>
            <div class="record-subtitle">
                {safe(item.get("company"))}
            </div>
            <span class="record-date">
                {safe(item.get("years"))}
            </span>
        </div>
        """))

def show_skills(items):
    if not items:
        st.html('<div class="empty-state">No skills information found.</div>')
        return
    tags = []
    for group in items:
        for skill in str(group).split(","):
            skill = skill.strip()
            if skill:
                tags.append(
                    f'<span class="skill-tag">{safe(skill)}</span>'
                )
    if tags:
        st.html(f'<div>{"".join(tags)}</div>')
    else:
        st.html('<div class="empty-state">No skills information found.</div>')

# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:
    st.html(dedent("""
    <div class="brand">
        <div class="brand-symbol">✦</div>
        <div>
            <div class="brand-name">CV INTEL</div>
            <div class="brand-caption">DOCUMENT INTELLIGENCE</div>
        </div>
    </div>
    <div class="sidebar-label">WORKSPACE</div>
    <div style="
        background:#263B5B;
        border:1px solid #3A5275;
        border-radius:10px;
        padding:12px 13px;
        color:white;
        font-size:13px;
        font-weight:700;
    ">
        ▣ &nbsp; CV Extractor
    </div>
    <div class="sidebar-info">
        <div class="sidebar-info-title">
            AI-powered extraction
        </div>
        <div class="sidebar-info-text">
            Transform unstructured resumes into organized,
            structured information.
        </div>
    </div>
    <div class="sidebar-label">HOW IT WORKS</div>
    <div style="
        color:#AAB9CF;
        font-size:12px;
        line-height:2.5;
        padding-left:5px;
    ">
        <div>01 &nbsp; Upload your CV</div>
        <div>02 &nbsp; Extract information</div>
        <div>03 &nbsp; Review results</div>
        <div>04 &nbsp; Export as JSON</div>
    </div>
    """))

# =====================================================
# TOP HEADER
# =====================================================
st.html("""
<div class="eyebrow">INTELLIGENT DOCUMENT PROCESSING</div>
<div class="main-title">CV Information Extractor</div>
<div class="main-subtitle">
    Transform resumes into structured, readable information.
    Upload a PDF and let AI organize the details for you.
</div>
""")
st.html('<div class="header-line"></div>')

# =====================================================
# UPLOAD SECTION
# =====================================================
st.html("""
<div class="upload-heading">Upload your resume</div>
<div class="upload-description">
    Select a PDF document to begin the extraction process.
</div>
""")

# This is the actual uploader, not a decorative HTML box.
uploaded_file = st.file_uploader(
    "Drop your CV here or browse files",
    type=["pdf"],
    help="Only PDF files are supported.",
    label_visibility="visible"
)
st.html('<div class="upload-hint">Supported format: PDF</div>')

# =====================================================
# SELECTED FILE + EXTRACTION
# =====================================================
if uploaded_file:
    file_bytes = uploaded_file.getvalue()
    file_size = len(file_bytes) / (1024 * 1024)
    file_hash = hashlib.sha256(file_bytes).hexdigest()
    if st.session_state.get("cv_file_hash") != file_hash:
        st.session_state.pop("cv_data", None)
        st.session_state.pop("cv_filename", None)
        st.session_state["cv_file_hash"] = file_hash
    st.html(
        f'<div class="file-preview">'
        f'<div class="file-icon">PDF</div>'
        f'<div class="file-details">'
        f'<div class="file-name">{safe(uploaded_file.name)}</div>'
        f'<div class="file-size">{file_size:.2f} MB · Ready for extraction</div>'
        f'</div><div class="file-status">✓ Ready</div></div>'
    )
    if st.button(
        "✦  Extract CV Information",
        use_container_width=True
    ):
        if not API_URL or not API_KEY:
            st.error(
                "API_URL or API_KEY is missing from your .env file."
            )
        else:
            headers = {
                "Authorization": f"Bearer {API_KEY}"
            }
            files = {
                "file": (
                    uploaded_file.name,
                    file_bytes,
                    "application/pdf"
                )
            }
            with st.spinner("AI is analyzing your resume..."):
                try:
                    response = requests.post(
                        API_URL,
                        headers=headers,
                        files=files,
                        timeout=300
                    )
                    if response.ok:
                        result = response.json()
                        extracted_data = (
                            result.get("extracted_data")
                            if isinstance(result, dict)
                            else None
                        )
                        if not is_valid_extracted_data(extracted_data):
                            st.error(
                                "Unexpected API response: expected "
                                "'extracted_data' with list-shaped education, "
                                "experience, and skills fields."
                            )
                        else:
                            st.session_state["cv_data"] = extracted_data
                            st.session_state["cv_filename"] = uploaded_file.name
                            st.session_state["cv_file_hash"] = file_hash
                            st.success(
                                "Your CV has been processed successfully."
                            )
                    else:
                        st.error(
                            f"API Error: {response.status_code}"
                        )
                        st.code(response.text)
                except ValueError as error:
                    st.error(f"Unexpected API response: {error}")
                except requests.exceptions.RequestException as error:
                    st.error(f"Connection error: {error}")
else:
    st.session_state.pop("cv_data", None)
    st.session_state.pop("cv_filename", None)
    st.session_state.pop("cv_file_hash", None)
# =====================================================
# RESULTS DASHBOARD
# =====================================================
if "cv_data" in st.session_state:
    data = st.session_state["cv_data"]
    st.html('<div class="header-line"></div>')
    # -------------------------------------------------
    # PERSONAL PROFILE
    # -------------------------------------------------
    st.html(dedent(f"""
    <div class="profile-card">
        <div class="profile-label">PERSONAL PROFILE</div>
        <div class="profile-name">
            {safe(data.get("full_name"))}
        </div>
        <div class="profile-email">
            ✉ &nbsp; {safe(data.get("email"))}
        </div>
    </div>
    """))
    # -------------------------------------------------
    # EDUCATION + EXPERIENCE
    # -------------------------------------------------
    col1, col2 = st.columns(2, gap="large")
    with col1:
        with st.container(border=True):
            st.html(
                '<div class="section-heading">'
                '<span class="section-icon">▤</span>'
                'Education</div>'
            )
            show_education(data.get("education") or [])
    with col2:
        with st.container(border=True):
            st.html(
                '<div class="section-heading">'
                '<span class="section-icon">◷</span>'
                'Experience</div>'
            )
            show_experience(data.get("experience") or [])
    # -------------------------------------------------
    # SKILLS
    # -------------------------------------------------
    st.write("")
    with st.container(border=True):
        st.html(
            '<div class="section-heading">'
            '<span class="section-icon">✧</span>'
            'Skills & Technologies</div>'
        )
        show_skills(data.get("skills") or [])

    # -------------------------------------------------
    # DOWNLOAD JSON
    # -------------------------------------------------
    st.write("")
    json_data = json.dumps(
        data,
        ensure_ascii=False,
        indent=4
    )
    st.download_button(
        label="↓  Download extracted data",
        data=json_data,
        file_name="extracted_cv.json",
        mime="application/json",
        use_container_width=True
    )
# =====================================================
# FOOTER
# =====================================================
st.html("""
<div class="footer">
    CV INTELLIGENCE · AI-POWERED DOCUMENT EXTRACTION
</div>
""")