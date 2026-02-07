import streamlit as st

from resume_generator import generate_ai_summary
from resume_pdf import create_resume_pdf
from drive_uploader import upload_pdf


if "resume_data" not in st.session_state:
    st.session_state.resume_data = {}

data = st.session_state.resume_data






# ---------- Page Config ----------
st.set_page_config(
    page_title="GenAI Resume Studio",
    page_icon="📄",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main-title {
    font-size:42px;
    font-weight:700;
}
.sub-title {
    font-size:18px;
    color:gray;
}
.section {
    background:#0e1117;
    padding:20px;
    border-radius:14px;
    margin-bottom:18px;
    border:1px solid #222;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown('<div class="main-title">GenAI Resume Studio</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">AI Resume Generator + Google Drive Upload</div>', unsafe_allow_html=True)

st.divider()

# ---------- Sidebar ----------
st.sidebar.title("Resume Builder Flow")

step = st.sidebar.radio(
    "Steps",
    [
        "1️⃣ Profile",
        "2️⃣ Education",
        "3️⃣ Experience",
        "4️⃣ Skills",
        "5️⃣ Projects",
        "6️⃣ Finish"
    ]
)

resume_style = st.sidebar.selectbox(
    "Resume Style",
    ["ATS Optimized", "Developer", "Corporate", "Fresher"]
)

target_role = st.sidebar.text_input("Target Job Role")

# ---------- Data Store ----------
if "resume_data" not in st.session_state:
    st.session_state.resume_data = {}

data = st.session_state.resume_data

# ---------- PROFILE ----------
if step == "1️⃣ Profile":
    st.subheader("👤 Basic Profile")

    col1, col2 = st.columns(2)

    with col1:
        data["name"] = st.text_input("Full Name")
        data["email"] = st.text_input("Email")
        data["phone"] = st.text_input("Phone")

    with col2:
        data["city"] = st.text_input("City")
        data["linkedin"] = st.text_input("LinkedIn URL")
        data["github"] = st.text_input("GitHub URL")

    data["summary"] = st.text_area("Professional Summary", height=120)
    data["hobbies"] = st.text_input("Hobbies (comma separated)")

# ---------- EDUCATION ----------
if step == "2️⃣ Education":
    st.subheader("🎓 Education")

    st.markdown("### Class 10th")
    c1, c2, c3 = st.columns(3)
    data["10_school"] = c1.text_input("School")
    data["10_board"] = c2.text_input("Board")
    data["10_percent"] = c3.text_input("Percentage")

    st.markdown("### Class 12th")
    c1, c2, c3 = st.columns(3)
    data["12_school"] = c1.text_input("School ")
    data["12_board"] = c2.text_input("Board ")
    data["12_percent"] = c3.text_input("Percentage ")

    st.markdown("### Graduation")
    c1, c2, c3 = st.columns(3)
    data["grad_degree"] = c1.text_input("Degree")
    data["grad_college"] = c2.text_input("College")
    data["grad_score"] = c3.text_input("CGPA / %")

    data["certifications"] = st.text_area("Certifications")

# ---------- EXPERIENCE ----------
if step == "3️⃣ Experience":
    st.subheader("💼 Experience")

    data["company"] = st.text_input("Company")
    data["role"] = st.text_input("Role")
    data["duration"] = st.text_input("Duration")
    data["work"] = st.text_area("Work Description", height=150)

# ---------- SKILLS ----------
if step == "4️⃣ Skills":
    st.subheader("🧠 Skills")

    data["skills"] = st.text_area(
        "Skills (comma separated)",
        height=150
    )

# ---------- PROJECTS ----------
if step == "5️⃣ Projects":
    st.subheader("🚀 Projects")

    data["project1"] = st.text_area("Project 1", height=120)
    data["project2"] = st.text_area("Project 2", height=120)

# ---------- FINISH ----------

         

if step == "6️⃣ Finish":

    st.subheader("✅ Generate Resume")

    data["target_role"] = target_role

    if st.button("Generate Resume PDF"):

        with st.spinner("Generating AI summary..."):
            ai_summary = generate_ai_summary(
                dict(data),
                target_role
            )

        # PDF create
        pdf_file = create_resume_pdf(
            data,
            ai_summary
        )

        # Download button
        with open(pdf_file, "rb") as f:
            st.download_button(
                "⬇ Download Resume PDF",
                f,
                file_name="resume.pdf"
            )

        # ✅ Drive upload
        with st.spinner("Uploading to Google Drive..."):
            link = upload_pdf(
                pdf_file,
                data.get("name", "resume") + ".pdf"
            )

        st.success("Uploaded to Google Drive ✅")

        st.write("🔗 Shareable Link:")
        st.code(link)

    st.divider()
    st.subheader("DEBUG DATA")
    st.json(data)

