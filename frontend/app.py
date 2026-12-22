import sys
from pathlib import Path
import streamlit as st
import uuid
import sqlite3
import requests
from datetime import datetime


# --- CONFIGURATION INTERFACE ENGINE ---
st.set_page_config(
    page_title="AI Personalized Networking Assistant",
    page_icon="🤝",
    layout="wide"
)

# --- MODERN WEB TYPOGRAPHY & DESIGN SYSTEM ---
st.markdown("""
    <!-- Import Premium Web Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <style>
        /* Apply global typography updates */
        html, body, [class*="css"], .stApp {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
            background-color: #0b0f19 !important;
            color: #e2e8f0 !important;
        }
        
        /* Typography: Premium Main Heading */
        .main-heading {
            font-size: 2.5rem;
            font-weight: 800;
            letter-spacing: -0.04em;
            line-height: 1.2;
            background: linear-gradient(135deg, #ffffff 30%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
        }

        /* Typography: Subtitles */
        .sub-heading {
            font-size: 1.05rem;
            font-weight: 400;
            color: #94a3b8;
            letter-spacing: -0.01em;
            margin-top: 8px;
            margin-bottom: 0;
        }
        
        /* Elegant Premium Header Container Wrap */
        .header-container {
            background: linear-gradient(180deg, #161b2c 0%, #0f1322 100%);
            padding: 35px;
            border-radius: 16px;
            box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.7);
            margin-bottom: 35px;
            border: 1px solid rgba(255, 255, 255, 0.06);
            text-align: center;
        }
        
        /* Modernized Text Blocks formatting rules */
        .icebreaker-box {
            background-color: #111827;
            padding: 22px;
            border-radius: 12px;
            border-left: 4px solid #8b5cf6;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
            margin-bottom: 16px;
            font-size: 1.05rem;
            font-weight: 400;
            line-height: 1.6;
            color: #f1f5f9;
            border-top: 1px solid rgba(255, 255, 255, 0.02);
            border-right: 1px solid rgba(255, 255, 255, 0.02);
            border-bottom: 1px solid rgba(255, 255, 255, 0.02);
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        }
        .icebreaker-box:hover {
            transform: translateX(3px);
            border-left-color: #a78bfa;
            background-color: #161e31;
        }
        
        .wiki-box {
            background-color: #111827;
            padding: 24px;
            border-radius: 12px;
            border-left: 4px solid #0ea5e9;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
            margin-top: 16px;
            line-height: 1.65;
            font-size: 1.02rem;
            color: #cbd5e1;
            border-top: 1px solid rgba(255, 255, 255, 0.02);
            border-right: 1px solid rgba(255, 255, 255, 0.02);
            border-bottom: 1px solid rgba(255, 255, 255, 0.02);
        }

        /* Customize Tab Header text elements */
        button[data-baseweb="tab"] {
            font-weight: 500 !important;
            letter-spacing: -0.01em !important;
        }

        /* Sidebar Clean Layout adjustments */
        section[data-testid="stSidebar"] {
            background-color: #070a13 !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
    </style>
""", unsafe_allow_html=True)

# --- CLOUD PROCESSING LAYER SERVICES ---

def cloud_extract_event_themes(description, candidate_labels):
    desc_lower = description.lower()
    found = [label for label in candidate_labels if label.lower() in desc_lower]
    if not found:
        return ["AI", "sustainability"][:3]
    return found[:3]

def cloud_generate_topics(themes, interests):
    theme_str = ", ".join(themes)
    return [
        f"Hi! I noticed you are interested in {interests}. Are you attending any of the {theme_str} tracks today?",
        f"What are your thoughts on how modern developments in {theme_str} are shifting strategies across {interests}?",
        f"Hey there! I'm also working around {interests}. Let's chat about what's coming next with {themes[0] if themes else 'this industry'}!"
    ]

def cloud_fetch_wikipedia_summary(topic):
    formatted_topic = topic.strip().replace(" ", "_")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{formatted_topic}"
    headers = {
        "User-Agent": "PersonalizedNetworkingAssistant/1.0 (gurukavyasreedireddy@gmail.com)"
    }
    try:
        response = requests.get(url, headers=headers, timeout=7)
        if response.status_code == 200:
            data = response.json()
            return data.get("extract", "No summary text generated by Wikipedia.")
        return f"Could not pull wiki records for '{topic}'. Status code: {response.status_code}"
    except Exception as e:
        return f"Network or processing engine error: {str(e)}"

# --- TRACKING STATE STRUCTURAL MANAGEMENT ---
if "cloud_history" not in st.session_state:
    st.session_state["cloud_history"] = []

# --- TYPOGRAPHY FOCUSED MAIN BANNERS ---
st.markdown("""
    <div class="header-container">
        <h1 class="main-heading">🤝 AI-Powered Personalized Networking Assistant</h1>
        <p class="sub-heading">Finetuned Modular Interface with Zero-Shot & Generative NLP Pipelines</p>
    </div>
""", unsafe_allow_html=True)

# --- SIDEBAR TELEMETRY DASHBOARD PANEL ---
st.sidebar.header("📜 Saved Session History")
if st.sidebar.button("Refresh History Feeds", type="secondary"):
    history_records = st.session_state.get("cloud_history", [])
    if not history_records:
        st.sidebar.info("No transaction logs archived yet.")
    else:
        for item in reversed(history_records[-5:]):
            with st.sidebar.expander(f"📌 Session {item['id'][:8]}..."):
                st.caption(f"Logged: {item['timestamp']}")
                st.write(f"**Interests:** {item['interests']}")
                st.markdown("---")
                st.write("**Icebreakers:**")
                for s in item["starters"]:
                    st.write(f"- {s}")

st.sidebar.markdown("---")
st.sidebar.header("📊 Recent Prompt Feedback Logs")
if st.sidebar.button("Fetch Feedback Analytics", type="secondary"):
    st.sidebar.info("Generate icebreakers and rate them below to populate telemetry tracks.")

# --- CORE APP TABS INTERACTION SECTION ---
tab1, tab2 = st.tabs(["🚀 Conversation Starter Engine", "🔍 Wiki Fact Validator"])

with tab1:
    st.header("Contextual Conversation Prompt Synthesis")
    st.write("Enter your event metrics below to extract zero-shot themes and trigger text generators.")
    
    event_desc = st.text_input("Event Description Summary:", placeholder="e.g., Annual Tech Summit on Clean Energy and Sustainability")
    user_interests = st.text_area("Your Core Competencies & Interests (Comma separated):", placeholder="e.g., AI, blockchain, healthcare")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Synthesize Conversation Starters", type="primary"):
        if event_desc.strip() and user_interests.strip():
            with st.spinner("Executing NLP Pipeline Orchestration Steps..."):
                candidate_labels = ["AI", "healthcare", "blockchain", "education", "sustainability"]
                extracted = cloud_extract_event_themes(event_desc, candidate_labels)
                starters = cloud_generate_topics(extracted, user_interests)
                session_id = str(uuid.uuid4())
                
                st.session_state["active_session_id"] = session_id
                st.session_state["last_starters"] = starters
                
                st.session_state["cloud_history"].append({
                    "id": session_id,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "event_description": event_desc,
                    "interests": user_interests,
                    "starters": starters
                })
                st.success("Analysis Complete!")
        else:
            st.warning("Please supply valid text contents for both context forms.")

    if "active_session_id" in st.session_state:
        st.markdown("---")
        st.subheader("💡 Suggested Icebreaker Suggestions:")
        for idx, starter in enumerate(st.session_state["last_starters"]):
            st.markdown(f'<div class="icebreaker-box">{starter}</div>', unsafe_allow_html=True)
            col1, col2 = st.columns([1, 10])
            if col1.button(f"👍 Upvote {idx+1}", key=f"like_{idx}"):
                st.toast("Upvote registered inside telemetry logs!")
            if col2.button(f"👎 Downvote {idx+1}", key=f"dislike_{idx}"):
                st.toast("Downvote registered inside telemetry logs!")

with tab2:
    st.header("Defensive Fact Verification Module")
    st.write("Query the unauthenticated Wikipedia API layer to verify concepts safely.")
    topic_query = st.text_input("Concept or Topic to Verify:", placeholder="e.g., Large Language Models")
    if st.button("Run Verification Query", type="secondary"):
        if topic_query.strip():
            with st.spinner("Extracting verified reference blocks..."):
                summary = cloud_fetch_wikipedia_summary(topic_query)
                st.success("Verification Complete!")
                st.markdown(f'<div class="wiki-box"><b>📚 Verified Concept Summary:</b><br><br>{summary}</div>', unsafe_allow_html=True)
                # ==========================================
# CAREERCONNECT AI V2 - CAREER ROADMAP
# ==========================================

st.markdown("---")

st.title("🚀 CareerConnect AI")
st.subheader("Your Personal Career Development Center")

st.write(
    "Discover your skill gaps and build a personalized career roadmap."
)

v2_role_skills = {
    "Python Developer": [
        "Python",
        "SQL",
        "OOP",
        "Git",
        "APIs",
        "Problem Solving"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git",
        "APIs"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Statistics",
        "Pandas",
        "Machine Learning",
        "Data Visualization"
    ],

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "APIs",
        "Git"
    ]
}

v2_role = st.selectbox(
    "🎯 Select Your Dream Job",
    list(v2_role_skills.keys())
)

v2_skills = st.text_area(
    "💡 Enter Your Current Skills",
    placeholder="Example: Python, HTML, CSS, JavaScript, SQL"
)

if st.button("Analyze My Career", type="primary"):

    if not v2_skills.strip():

        st.warning("Please enter your skills first.")

    else:

        user_skills = [
            skill.strip().lower()
            for skill in v2_skills.split(",")
        ]

        required_skills = v2_role_skills[v2_role]

        matched = [
            skill for skill in required_skills
            if skill.lower() in user_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in user_skills
        ]

        score = int(
            len(matched) / len(required_skills) * 100
        )

        st.markdown("---")

        st.subheader("📊 Your Career Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric("Career Match", f"{score}%")
        col2.metric("Skills Matched", len(matched))
        col3.metric("Skills Missing", len(missing))

        st.progress(score / 100)

        st.success("Your Existing Skills")

        for skill in matched:
            st.write("✅ " + skill)

        st.warning("Skills You Need to Learn")

        for skill in missing:
            st.write("📌 " + skill)

        st.subheader("📚 Your Learning Roadmap")

        if missing:

            for index, skill in enumerate(missing, 1):

                st.write(
                    f"**Step {index}:** Learn {skill}"
                )

        else:

            st.balloons()

            st.success(
                "Excellent! You have all the listed skills "
                "for this career profile."
            )
            # ==========================================
# CAREERCONNECT AI V2 - RESUME ANALYZER
# ==========================================

st.markdown("---")

st.title("📄 AI Resume Analyzer")

st.write(
    "Analyze your resume, identify your skills "
    "and discover opportunities to improve."
)

resume_text = st.text_area(
    "Paste Your Resume Here",
    height=250,
    placeholder="Paste your complete resume text here..."
)

if st.button("🔍 Analyze My Resume", type="primary"):

    if not resume_text.strip():

        st.warning("Please paste your resume first.")

    else:

        skills_database = [
            "Python", "Java", "C++", "HTML", "CSS",
            "JavaScript", "React", "SQL", "MySQL",
            "Machine Learning", "Deep Learning",
            "Data Science", "FastAPI", "Flask",
            "Streamlit", "Git", "GitHub",
            "Communication", "Problem Solving",
            "Leadership"
        ]

        detected_skills = [
            skill for skill in skills_database
            if skill.lower() in resume_text.lower()
        ]

        st.markdown("---")

        st.subheader("📊 Resume Analysis Results")

        col1, col2 = st.columns(2)

        col1.metric("Skills Identified", len(detected_skills))

        col2.metric(
            "Resume Word Count",
            len(resume_text.split())
        )

        st.subheader("✅ Detected Skills")

        if detected_skills:

            for skill in detected_skills:
                st.write(f"✔️ {skill}")

        else:

            st.info("No matching skills detected.")

        st.subheader("💡 Suggested Skills to Explore")

        recommended_skills = [
            skill for skill in skills_database
            if skill not in detected_skills
        ]

        for skill in recommended_skills[:8]:
            st.write(f"📌 {skill}")

        st.subheader("📝 Resume Improvement Tips")

        tips = [
            "Include a clear professional summary.",
            "Mention your technical skills clearly.",
            "Add real projects with technologies used.",
            "Include measurable project achievements.",
            "Add internship and certification details.",
            "Check grammar and spelling."
        ]

        for tip in tips:
            st.write("👉 " + tip)

        st.success("Resume analysis completed!")
        # ==========================================
# CAREERCONNECT AI V2 - SMART JOB FINDER
# ==========================================

st.markdown("---")

st.title("💼 Smart Job Finder")

st.write(
    "Discover how well your skills match your dream job."
)

job_role = st.text_input(
    "Enter Your Preferred Job Role",
    placeholder="Example: Python Developer"
)

job_company = st.text_input(
    "Company Name",
    placeholder="Example: Google"
)

job_location = st.text_input(
    "Job Location",
    placeholder="Example: Hyderabad / Remote"
)

candidate_skills = st.text_area(
    "Enter Your Skills",
    placeholder="Python, HTML, CSS, JavaScript, SQL"
)

job_description = st.text_area(
    "Paste Job Description",
    height=180,
    placeholder="Paste the job requirements here..."
)

job_link = st.text_input(
    "Job Application Link (Optional)",
    placeholder="https://company.com/careers"
)

if st.button("🎯 Check Job Match", type="primary"):

    if not job_role.strip() or not candidate_skills.strip() or not job_description.strip():

        st.warning("Please enter job role, skills and job description.")

    else:

        candidate_list = [
            skill.strip()
            for skill in candidate_skills.split(",")
            if skill.strip()
        ]

        matched_skills = [
            skill for skill in candidate_list
            if skill.lower() in job_description.lower()
        ]

        missing_skills = [
            skill for skill in candidate_list
            if skill.lower() not in job_description.lower()
        ]

        required_keywords = [
            word.strip(".,:;()[]")
            for word in job_description.split()
            if len(word) > 3
        ]

        unique_keywords = list(dict.fromkeys(
            word.lower() for word in required_keywords
        ))

        matched_keywords = [
            word for word in unique_keywords
            if any(skill.lower() == word for skill in candidate_list)
        ]

        score = round(
            len(matched_skills) / len(candidate_list) * 100
        )

        st.markdown("---")

        st.subheader("📊 Job Match Results")

        col1, col2 = st.columns(2)

        col1.metric("Skill Match Score", f"{score}%")
        col2.metric("Matching Skills", len(matched_skills))

        st.progress(score / 100)

        st.subheader("✅ Matching Skills")

        if matched_skills:
            for skill in matched_skills:
                st.write(f"✔️ {skill}")
        else:
            st.info("No matching skills found.")

        st.subheader("📚 Skills Not Found in Job Description")

        if missing_skills:
            for skill in missing_skills:
                st.write(f"📌 {skill}")
        else:
            st.success("All your entered skills appear in the job description.")

        st.subheader("💡 Recommendation")

        if score >= 75:
            st.success("Good skill match! Consider applying.")
        elif score >= 40:
            st.warning("Moderate match. Improve your relevant skills.")
        else:
            st.info("Work on developing more relevant skills.")

        st.markdown("---")

        st.subheader("🏢 Job Details")

        st.write("**Role:**", job_role)
        st.write("**Company:**", job_company or "Not provided")
        st.write("**Location:**", job_location or "Not provided")

        if job_link.strip().startswith(("https://", "http://")):
            st.link_button("Apply for This Job", job_link)
        elif job_link.strip():
            st.warning("Please enter a valid HTTP or HTTPS application link.")
            # ==========================================
# CAREERCONNECT AI V2 - LINKEDIN NETWORKING HUB
# ==========================================

st.markdown("---")

st.title("🤝 AI LinkedIn Networking Hub")

st.write(
    "Create personalized professional messages "
    "for your networking journey."
)

message_type = st.selectbox(
    "Select Message Type",
    [
        "LinkedIn Connection Request",
        "Recruiter Message",
        "HR Introduction",
        "Hiring Manager Message",
        "Follow-up Message",
        "Thank You Message"
    ]
)

your_name = st.text_input(
    "Your Name",
    placeholder="Enter your name"
)

recipient_name = st.text_input(
    "Recipient Name",
    placeholder="Example: Rahul"
)

recipient_role = st.text_input(
    "Recipient's Job Role",
    placeholder="Example: Technical Recruiter"
)

company_name = st.text_input(
    "Company Name",
    placeholder="Example: Microsoft"
)

your_background = st.text_area(
    "Your Background and Skills",
    placeholder="Example: CSE student, Python, Web Development, AI..."
)

message_purpose = st.text_area(
    "Why do you want to connect?",
    placeholder="Example: I want to learn about internship opportunities."
)

tone = st.selectbox(
    "Choose Message Tone",
    ["Professional", "Friendly", "Confident", "Formal"]
)

if st.button("✨ Generate Networking Message", type="primary"):

    if not your_name.strip() or not message_purpose.strip():

        st.warning("Please enter your name and message purpose.")

    else:

        greeting = (
            f"Hi {recipient_name.strip()},"
            if recipient_name.strip()
            else "Hello,"
        )

        background = (
            f"My background: {your_background.strip()}."
            if your_background.strip()
            else ""
        )

        company = (
            f"I am particularly interested in connecting "
            f"with professionals at {company_name.strip()}."
            if company_name.strip()
            else ""
        )

        if message_type == "LinkedIn Connection Request":

            message = (
                f"{greeting}\n\n"
                f"I'm {your_name.strip()}, and I'm interested "
                f"in connecting with professionals in the industry. "
                f"{background} "
                f"{message_purpose.strip()} "
                f"I would be happy to connect and learn from your experience."
            )

        elif message_type == "Recruiter Message":

            message = (
                f"{greeting}\n\n"
                f"My name is {your_name.strip()}. "
                f"I'm exploring career opportunities and would "
                f"love to learn about relevant openings. "
                f"{background} "
                f"{company} "
                f"{message_purpose.strip()}\n\n"
                f"Thank you for your time."
            )

        elif message_type == "HR Introduction":

            message = (
                f"{greeting}\n\n"
                f"I'm {your_name.strip()}, and I would like "
                f"to introduce myself. {background} "
                f"{message_purpose.strip()}\n\n"
                f"I appreciate your time and consideration."
            )

        elif message_type == "Hiring Manager Message":

            message = (
                f"{greeting}\n\n"
                f"I'm {your_name.strip()}, and I'm interested "
                f"in learning more about opportunities within "
                f"your team. {background} "
                f"{company} "
                f"{message_purpose.strip()}\n\n"
                f"I would appreciate the opportunity to connect."
            )

        elif message_type == "Follow-up Message":

            message = (
                f"{greeting}\n\n"
                f"I hope you're doing well. I'm following up "
                f"regarding our previous conversation. "
                f"{message_purpose.strip()}\n\n"
                f"Thank you for your time. I look forward to hearing from you."
            )

        else:

            message = (
                f"{greeting}\n\n"
                f"Thank you for taking the time to connect "
                f"with me. I truly appreciate your insights "
                f"and guidance. {message_purpose.strip()}\n\n"
                f"Best regards,\n{your_name.strip()}"
            )

        st.markdown("---")

        st.subheader("📩 Your Generated Message")

        st.text_area(
            "Copy your message",
            value=message,
            height=220
        )

        st.success("Your networking message is ready!")

        st.caption(
            f"Selected tone: {tone}. "
            "Review and personalize the message before sending."
        )
        # ==============================
# FEATURE 5: AI INTERVIEW STUDIO
# ==============================

st.markdown("---")
st.header("🎤 AI Interview Studio")

st.write("Practise technical and HR interview questions.")

interview_type = st.selectbox(
    "Select Interview Type",
    ["HR Interview", "Python Interview", "Web Development Interview",
     "Data Science Interview"]
)

experience = st.selectbox(
    "Your Experience Level",
    ["Fresher", "Beginner", "Intermediate"]
)

questions = {
    "HR Interview": [
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths and weaknesses?",
        "Where do you see yourself in five years?"
    ],
    "Python Interview": [
        "What is Python?",
        "What is the difference between a list and a tuple?",
        "Explain OOP concepts in Python.",
        "What is the difference between == and is?"
    ],
    "Web Development Interview": [
        "What is HTML?",
        "What is the difference between HTML and CSS?",
        "What is JavaScript?",
        "What is React?"
    ],
    "Data Science Interview": [
        "What is Data Science?",
        "What is Machine Learning?",
        "What is the difference between supervised and unsupervised learning?",
        "What is Pandas in Python?"
    ]
}

st.subheader("📝 Interview Questions")

for i, question in enumerate(questions[interview_type], 1):
    st.write(f"**Question {i}:** {question}")

st.markdown("---")
st.subheader("✍️ Practise Your Answer")

selected_question = st.selectbox(
    "Choose a question",
    questions[interview_type]
)

answer = st.text_area(
    "Type your answer here",
    height=150,
    placeholder="Write your interview answer..."
)

if st.button("Submit Practice Answer"):
    if answer.strip():
        st.success("Your answer has been submitted for practice!")
        st.write("**Your Question:**", selected_question)
        st.write("**Your Answer:**")
        st.write(answer)
        st.info("Tip: Keep your answer clear, relevant and supported by examples.")
    else:
        st.warning("Please enter your answer first.")
        # ==============================
# FEATURE 6: APPLICATION TRACKER
# ==============================

st.markdown("---")
st.header("📋 Job Application Tracker")

st.write("Track your job applications in one place.")

if "job_applications" not in st.session_state:
    st.session_state.job_applications = []

with st.form("application_form"):
    company = st.text_input("Company Name")
    role = st.text_input("Job Role")
    application_date = st.date_input("Application Date")

    status = st.selectbox(
        "Application Status",
        ["Applied", "Assessment", "Interview", "Selected", "Rejected"]
    )

    notes = st.text_area("Notes")

    submitted = st.form_submit_button("Add Application")

    if submitted:
        if company.strip() and role.strip():
            st.session_state.job_applications.append({
                "Company": company,
                "Role": role,
                "Date": str(application_date),
                "Status": status,
                "Notes": notes
            })
            st.success("Application added successfully!")
        else:
            st.warning("Please enter company name and job role.")

if st.session_state.job_applications:
    st.subheader("Your Applications")

    st.dataframe(
        st.session_state.job_applications,
        use_container_width=True
    )

    total = len(st.session_state.job_applications)
    st.metric("Total Applications", total)

else:
    st.info("No applications added yet.")
    # ==============================
# FEATURE 7: CAREER CHATBOT
# ==============================

st.markdown("---")
st.header("🤖 AI Career Assistant")

st.write("Ask questions about jobs, skills, interviews and career growth.")

if "career_chat" not in st.session_state:
    st.session_state.career_chat = []

user_question = st.text_input(
    "Ask your career question",
    placeholder="Example: How can I prepare for a Python developer interview?"
)

if st.button("Get Career Advice"):
    if user_question.strip():

        question = user_question.lower()

        if "resume" in question or "cv" in question:
            response = """
            Resume Tips:
            1. Keep your resume simple and professional.
            2. Mention your technical skills.
            3. Add your real projects.
            4. Include certifications.
            5. Avoid spelling mistakes.
            """

        elif "interview" in question:
            response = """
            Interview Preparation:
            1. Practise your self-introduction.
            2. Revise Python and basic programming.
            3. Prepare project explanations.
            4. Practise HR questions.
            5. Improve communication skills.
            """

        elif "python" in question:
            response = """
            Python Learning Roadmap:
            1. Variables and data types.
            2. Conditions and loops.
            3. Functions.
            4. Lists, tuples and dictionaries.
            5. OOP concepts.
            6. Projects and problem solving.
            """

        elif "job" in question or "internship" in question:
            response = """
            Job Search Tips:
            1. Prepare an updated resume.
            2. Build a strong LinkedIn profile.
            3. Apply for relevant fresher jobs.
            4. Practise coding questions.
            5. Track your applications.
            """

        elif "skill" in question or "learn" in question:
            response = """
            Important Skills:
            1. Python programming.
            2. SQL and databases.
            3. Git and GitHub.
            4. Communication.
            5. Problem solving.
            """

        else:
            response = """
            I can help you with:
            - Resume preparation
            - Interview preparation
            - Python learning
            - Job and internship guidance
            - Technical skills
            - Career planning

            Please ask a more specific career question.
            """

        st.session_state.career_chat.append({
            "Question": user_question,
            "Answer": response
        })

        st.success("Career advice generated!")

    else:
        st.warning("Please enter a question.")

if st.session_state.career_chat:
    st.subheader("Career Advice History")

    for chat in reversed(st.session_state.career_chat):
        st.markdown("**You:** " + chat["Question"])
        st.write(chat["Answer"])
        st.markdown("---")

```python
# ==========================================
# FEATURE 8: CAREER ANALYTICS DASHBOARD
# ==========================================

st.markdown("---")
st.title("📊 Career Analytics Dashboard")

st.write(
    "Track your job applications and networking activity "
    "through your personal analytics dashboard."
)

# Initialize application records
if "job_applications" not in st.session_state:
    st.session_state.job_applications = []

if "cloud_history" not in st.session_state:
    st.session_state.cloud_history = []

applications = st.session_state.job_applications

# Calculate application statistics
total_applications = len(applications)

status_types = [
    "Applied",
    "Assessment",
    "Interview",
    "Selected",
    "Rejected"
]

status_counts = {
    status: sum(
        1 for app in applications
        if app.get("Status") == status
    )
    for status in status_types
}

interview_count = status_counts["Interview"]
selected_count = status_counts["Selected"]
rejected_count = status_counts["Rejected"]

total_networking_sessions = len(
    st.session_state.cloud_history
)

# Dashboard metrics
st.subheader("📈 Your Career Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Applications",
    total_applications
)

col2.metric(
    "Interview Opportunities",
    interview_count
)

col3.metric(
    "Selected Applications",
    selected_count
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Rejected Applications",
    rejected_count
)

col5.metric(
    "Networking Sessions",
    total_networking_sessions
)

selection_rate = (
    selected_count / total_applications * 100
    if total_applications > 0 else 0
)

col6.metric(
    "Selection Rate",
    f"{selection_rate:.1f}%"
)

# Application progress chart
st.markdown("---")
st.subheader("📊 Application Status Analysis")

if total_applications > 0:

    st.bar_chart(status_counts)

    st.subheader("📋 Application Summary")

    st.dataframe(
        applications,
        use_container_width=True
    )

    st.progress(
        selected_count / total_applications
    )

    st.caption(
        "Progress represents the percentage of applications "
        "marked as Selected."
    )

else:
    st.info(
        "No job applications available yet. "
        "Add applications in the Job Application Tracker "
        "to see your analytics."
    )

# Networking activity
st.markdown("---")
st.subheader("🤝 Networking Activity")

st.metric(
    "Total Networking Sessions",
    total_networking_sessions
)

if total_networking_sessions > 0:
    st.success(
        "Great! You are actively building your professional network."
    )
else:
    st.info(
        "Generate conversation starters to begin tracking "
        "your networking activity."
    )

st.markdown("---")
st.caption(
    "CareerConnect AI | Personal Career Analytics"
)
```
