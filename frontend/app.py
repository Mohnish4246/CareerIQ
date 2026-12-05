import requests
import streamlit as st
import pandas as pd
from services.api import APIClient
import hashlib
import re

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Career Intelligence | AI Platform",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #172033;
        --muted: #64748b;
        --primary: #4f46e5;
        --primary-dark: #4338ca;
        --teal: #0f766e;
        --surface: #ffffff;
        --line: #e5eaf2;
        --soft: #f5f7fb;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #f4f7fb;
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(244, 247, 251, 0.92);
    }

    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid var(--line);
    }

    [data-testid="stSidebar"] * {
        color: #334155;
    }

    [data-testid="stSidebar"] h2 {
        color: #1e293b;
        font-weight: 800;
        letter-spacing: -0.5px;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        border-radius: 10px;
        padding: 8px 10px;
        transition: background 0.2s ease;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: #eef2ff;
    }

    .block-container {
        max-width: 1320px;
        padding-top: 2.1rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4 {
        color: #172033;
        letter-spacing: -0.035em;
    }

    p, .stMarkdown {
        color: #475569;
    }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 34px 38px;
        border-radius: 24px;
        background: linear-gradient(115deg, #312e81 0%, #4338ca 52%, #0f766e 100%);
        border: 1px solid rgba(255,255,255,0.22);
        box-shadow: 0 18px 45px rgba(49, 46, 129, 0.16);
        margin-bottom: 30px;
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 250px;
        height: 250px;
        right: -75px;
        top: -115px;
        border-radius: 50%;
        background: rgba(255,255,255,0.08);
        pointer-events: none;
    }

    .hero-eyebrow {
        color: #c7d2fe;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero-title {
        font-size: clamp(1.9rem, 3.4vw, 2.8rem);
        font-weight: 800;
        line-height: 1.15;
        color: #ffffff;
        margin-bottom: 14px;
        letter-spacing: -0.045em;
    }

    .hero-title span {
        color: #99f6e4;
    }

    .hero-description {
        color: #e0e7ff;
        font-size: 1rem;
        line-height: 1.75;
        max-width: 760px;
    }

    .section-title {
        font-size: 1.35rem;
        font-weight: 800;
        color: #172033;
        margin: 12px 0 6px 0;
        letter-spacing: -0.03em;
    }

    .section-subtitle {
        color: #64748b;
        font-size: 0.93rem;
        margin-bottom: 20px;
    }

    .glass-card {
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 18px;
        padding: 23px;
        min-height: 128px;
        box-shadow: 0 5px 18px rgba(15, 23, 42, 0.035);
        transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
    }

    .glass-card:hover {
        transform: translateY(-3px);
        border-color: #c7d2fe;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.07);
    }

    .glass-card h4 {
        color: #1e293b;
        font-weight: 700;
        margin-top: 0;
        margin-bottom: 10px;
    }

    .metric-label {
        color: #64748b;
        font-size: 0.83rem;
        font-weight: 600;
        margin-bottom: 9px;
    }

    .metric-value {
        color: #1e293b;
        font-size: 1.5rem;
        font-weight: 800;
        letter-spacing: -0.03em;
    }

    .metric-note {
        color: #0f766e;
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 8px;
    }

    .result-card {
        background: linear-gradient(135deg, #eef2ff 0%, #ecfdf5 100%);
        border: 1px solid #c7d2fe;
        border-left: 5px solid #4f46e5;
        border-radius: 20px;
        padding: 28px;
        margin-top: 22px;
        box-shadow: 0 10px 28px rgba(79, 70, 229, 0.08);
    }

    .result-label {
        color: #4338ca;
        font-size: 0.76rem;
        font-weight: 800;
        letter-spacing: 1.3px;
        text-transform: uppercase;
    }

    .result-career {
        color: #172033;
        font-size: clamp(1.5rem, 3vw, 2rem);
        font-weight: 800;
        margin-top: 10px;
        letter-spacing: -0.035em;
    }

    .result-caption {
        color: #475569;
        font-size: 0.91rem;
        margin-top: 10px;
        line-height: 1.7;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(100deg, #4f46e5, #0f766e);
        color: #ffffff;
        border: 1px solid transparent;
        border-radius: 12px;
        padding: 0.72rem 1.15rem;
        font-weight: 700;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        color: #ffffff;
        border: 1px solid transparent;
        transform: translateY(-1px);
        box-shadow: 0 8px 20px rgba(79, 70, 229, 0.2);
    }

    div.stButton > button:focus,
    div[data-testid="stFormSubmitButton"] > button:focus {
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.18);
    }

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background: #ffffff !important;
        color: #172033 !important;
        border: 1px solid #dbe2ec !important;
        border-radius: 10px !important;
    }

    .stTextInput input:focus,
    .stNumberInput input:focus,
    .stTextArea textarea:focus {
        border-color: #818cf8 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.12) !important;
    }

    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {
        background: #ffffff;
        border-radius: 10px;
    }

    [data-testid="stSlider"] [data-baseweb="slider"] {
        padding-top: 0.45rem;
    }

    label, [data-testid="stWidgetLabel"] p {
        color: #334155 !important;
        font-weight: 600 !important;
    }

    [data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid var(--line);
        border-radius: 20px;
        padding: 24px 26px 20px;
        box-shadow: 0 6px 22px rgba(15, 23, 42, 0.035);
    }

    hr {
        border-color: #e5eaf2 !important;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    .footer {
        color: #94a3b8;
        font-size: 0.78rem;
        text-align: center;
        padding-top: 38px;
        line-height: 1.7;
    }

    @media (max-width: 768px) {
        .block-container {
            padding-top: 1.2rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero {
            padding: 25px 22px;
            border-radius: 18px;
        }

        .glass-card {
            padding: 18px;
            margin-bottom: 10px;
        }

        [data-testid="stForm"] {
            padding: 18px 16px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
# Initialize navigation state
if "selected_page" not in st.session_state:
    st.session_state["selected_page"] = "Overview"

if "page_to_open" not in st.session_state:
    st.session_state["page_to_open"] = None

# Apply button navigation BEFORE creating the radio widget
if st.session_state["page_to_open"]:
    st.session_state["selected_page"] = st.session_state["page_to_open"]
    st.session_state["page_to_open"] = None

with st.sidebar:
    st.markdown("## 🎯 CareerIQ")
    st.caption("AI-Powered Student Career Intelligence")

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "My Profile",
            "My Skills",
            "Career Prediction",
            "Career Explorer",
            "Skill Gap Analysis",
            "Learning Roadmap",
            "About",
        ],
        key="selected_page",
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("### API Connection")

    api_url = st.text_input(
        "FastAPI Base URL",
        value="http://127.0.0.1:8000",
        help="Use your deployed backend URL when testing online.",
    )

    token = st.text_input(
        "Access Token",
        type="password",
        help="Paste the JWT access token from your login endpoint.",
    )

    st.caption("🔒 Your token is used only for API requests in this session.")


api = APIClient(api_url, token)


# --------------------------------------------------
# HERO HEADER
# --------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-eyebrow">Student Career Intelligence Platform</div>
        <div class="hero-title">
            Discover your <span>career direction.</span>
        </div>
        <div class="hero-description">
            Turn your academic performance, technical skills, and practical
            experience into an AI-powered career prediction. Explore a
            data-driven starting point for your professional journey.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# OVERVIEW DASHBOARD
# --------------------------------------------------
if page == "Overview":

    st.markdown(
        """
        <div class="hero">
            <div class="hero-eyebrow">Welcome to CareerIQ</div>
            <div class="hero-title">
                Build your future with <span>career intelligence.</span>
            </div>
            <div class="hero-description">
                Explore career paths, understand your skills, and use
                machine learning insights to make more informed career
                decisions.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-title">Your Career Dashboard</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'Your starting point for career exploration and skill development.'
        '</div>',
        unsafe_allow_html=True,
    )

    # Dashboard metric cards
    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.markdown(
            """
            <div class="glass-card">
                <div class="metric-label">Career Guidance</div>
                <div class="metric-value">AI Powered</div>
                <div class="metric-note">Machine learning insights</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric2:
        st.markdown(
            """
            <div class="glass-card">
                <div class="metric-label">Career Paths</div>
                <div class="metric-value">Explore Roles</div>
                <div class="metric-note">Technology and analytics</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric3:
        st.markdown(
            """
            <div class="glass-card">
                <div class="metric-label">Skill Development</div>
                <div class="metric-value">Personalized</div>
                <div class="metric-note">Understand your strengths</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Get Started")

    action1, action2 = st.columns(2)

    with action1:
        st.markdown(
            """
            <div class="glass-card">
                <h4>🧠 Career Prediction</h4>
                <p>
                    Analyze your academic profile, skills, and experience
                    to receive an ML-based career prediction.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Open Career Prediction",
            key="overview_prediction",
            use_container_width=True,
        ):
            st.session_state["page_to_open"] = "Career Prediction"
            st.rerun()

    with action2:
        st.markdown(
            """
            <div class="glass-card">
                <h4>🧭 Career Explorer</h4>
                <p>
                    Discover career roles, learn about their responsibilities,
                    and review the skills commonly associated with them.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Explore Careers",
            key="overview_explorer",
            use_container_width=True,
        ):
            st.session_state["page_to_open"] = "Career Explorer"
            st.rerun()

    st.markdown("### Your Career Journey")

    journey1, journey2, journey3 = st.columns(3)

    with journey1:
        st.markdown(
            """
            <div class="glass-card">
                <h4>01 · Build Your Profile</h4>
                <p>
                    Keep your academic details, projects, certifications,
                    and experience organized.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with journey2:
        st.markdown(
            """
            <div class="glass-card">
                <h4>02 · Understand Your Skills</h4>
                <p>
                    Review your technical and professional skills
                    before exploring career options.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with journey3:
        st.markdown(
            """
            <div class="glass-card">
                <h4>03 · Explore Your Direction</h4>
                <p>
                    Use career predictions and role information
                    as a starting point for planning.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info(
        "Start by reviewing your profile and skills, then open "
        "Career Prediction to generate your career insight."
    )

# --------------------------------------------------
# MY PROFILE PAGE
# --------------------------------------------------

elif page == "My Profile":

    st.markdown(
        '<div class="section-title">My Profile</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'View and update your academic and career information.'
        '</div>',
        unsafe_allow_html=True,
    )

    if not token:
        st.warning("Enter your access token in the sidebar to load your profile.")

    else:
        try:
            profile = api.get_student_profile()

            with st.form("student_profile_form"):

                st.markdown("### Personal Information")

                col1, col2 = st.columns(2)

                with col1:
                    name = st.text_input(
                        "Full Name",
                        value=profile.get("name") or "",
                    )

                    age = st.number_input(
                        "Age",
                        min_value=16,
                        max_value=100,
                        value=int(profile["age"]) if profile.get("age") is not None else 21,
                    )

                    education = st.text_input(
                        "Education",
                        value=profile.get("education") or "",
                    )

                    college = st.text_input(
                        "College",
                        value=profile.get("college") or "",
                    )

                with col2:
                    degree = st.text_input(
                        "Degree",
                        value=profile.get("degree") or "",
                    )

                    semester = st.number_input(
                        "Semester",
                        min_value=1,
                        max_value=20,
                        value=int(profile["semester"]) if profile.get("semester") is not None else 1,
                    )

                    cgpa = st.number_input(
                        "CGPA",
                        min_value=0.0,
                        max_value=10.0,
                        value=float(profile["cgpa"]) if profile.get("cgpa") is not None else 0.0,
                        step=0.1,
                    )

                st.markdown("---")
                st.markdown("### Assessment Scores")

                col3, col4, col5 = st.columns(3)

                with col3:
                    communication = st.number_input(
                        "Communication",
                        min_value=0.0,
                        max_value=100.0,
                        value=float(profile["communication_score"]) if profile.get("communication_score") is not None else 0.0,
                    )

                with col4:
                    aptitude = st.number_input(
                        "Aptitude",
                        min_value=0.0,
                        max_value=100.0,
                        value=float(profile["aptitude_score"]) if profile.get("aptitude_score") is not None else 0.0,
                    )

                with col5:
                    problem_solving = st.number_input(
                        "Problem Solving",
                        min_value=0.0,
                        max_value=100.0,
                        value=float(profile["problem_solving_score"]) if profile.get("problem_solving_score") is not None else 0.0,
                    )

                st.markdown("---")
                st.markdown("### Career Preferences")

                career_interest = st.text_input(
                    "Career Interest",
                    value=profile.get("career_interest") or "",
                    placeholder="e.g. Artificial Intelligence, Data Science",
                )

                preferred_career = st.text_input(
                    "Preferred Career",
                    value=profile.get("preferred_career") or "",
                    placeholder="e.g. Data Scientist",
                )

                submitted = st.form_submit_button(
                    "Save Profile Changes",
                    use_container_width=True,
                    type="primary",
                )

                if submitted:

                    if len(name.strip()) < 2:
                        st.error("Please enter a valid name.")
                    else:
                        profile_data = {
                            "name": name.strip(),
                            "age": int(age),
                            "education": education.strip() or None,
                            "college": college.strip() or None,
                            "degree": degree.strip() or None,
                            "semester": int(semester),
                            "cgpa": float(cgpa),
                            "communication_score": float(communication),
                            "aptitude_score": float(aptitude),
                            "problem_solving_score": float(problem_solving),
                            "career_interest": career_interest.strip() or None,
                            "preferred_career": preferred_career.strip() or None,
                        }

                        try:
                            api.update_student_profile(profile_data)
                            st.success("Profile updated successfully!")
                            st.rerun()

                        except Exception as error:
                            st.error(f"Could not update profile: {error}")

        except Exception as error:
            st.error(f"Could not load profile: {error}")


# --------------------------------------------------
# MY SKILLS PAGE
# --------------------------------------------------

elif page == "My Skills":

    st.markdown(
        '<div class="section-title">My Skills</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'Manage your technical and professional skills.'
        '</div>',
        unsafe_allow_html=True,
    )

    if not token:
        st.warning("Enter your access token in the sidebar to manage your skills.")

    else:
        try:
            skills = api.get_student_skills()
            available_skills = api.get_all_skills()

            st.markdown("### Add a New Skill")

            # Exclude skills already added by the student.
            existing_ids = {
                int(skill["skill_id"]) for skill in skills
            }

            remaining_skills = [
                skill for skill in available_skills
                if int(skill["id"]) not in existing_ids
            ]

            if remaining_skills:
                with st.form("add_skill_form"):

                    selected_skill = st.selectbox(
                        "Select Skill",
                        remaining_skills,
                        format_func=lambda skill: (
                            f'{skill["name"]} ({skill["category"]})'
                        ),
                    )

                    new_level = st.slider(
                        "Your Proficiency Level",
                        min_value=1,
                        max_value=100,
                        value=50,
                    )

                    add_submitted = st.form_submit_button(
                        "Add Skill",
                        use_container_width=True,
                        type="primary",
                    )

                    if add_submitted:
                        try:
                            api.add_student_skill(
                                skill_id=int(selected_skill["id"]),
                                level=int(new_level),
                            )
                            st.success("Skill added successfully!")
                            st.rerun()

                        except Exception as error:
                            st.error(f"Could not add skill: {error}")

            else:
                st.info("You have already added all available skills.")

            st.divider()

            st.markdown("### Your Skills")

            if not skills:
                st.info("You haven't added any skills yet.")

            else:
                for skill in skills:

                    skill_id = int(skill["skill_id"])
                    skill_name = skill.get("name", "Unnamed Skill")
                    category = skill.get("category", "Other")
                    level = int(skill.get("level", 1))
                    level_label = skill.get("level_label", "Not specified")

                    with st.container(border=True):

                        col1, col2 = st.columns([3, 1])

                        with col1:
                            st.markdown(f"#### {skill_name}")
                            st.caption(category)
                            st.progress(
                                max(0, min(100, level)) / 100
                            )
                            st.caption(
                                f"Proficiency: {level}/100 · {level_label}"
                            )

                        with col2:
                            st.write("")
                            st.write("")

                            if st.button(
                                "Delete",
                                key=f"delete_skill_{skill_id}",
                                use_container_width=True,
                            ):
                                st.session_state[
                                    f"confirm_delete_skill_{skill_id}"
                                ] = True

                        if st.session_state.get(
                            f"confirm_delete_skill_{skill_id}",
                            False,
                        ):
                            st.warning(
                                f"Are you sure you want to delete {skill_name}?"
                            )

                            confirm_col1, confirm_col2 = st.columns(2)

                            with confirm_col1:
                                if st.button(
                                    "Confirm Delete",
                                    key=f"confirm_delete_{skill_id}",
                                    use_container_width=True,
                                    type="primary",
                                ):
                                    try:
                                        api.delete_student_skill(skill_id)
                                        st.session_state.pop(
                                            f"confirm_delete_skill_{skill_id}",
                                            None,
                                        )
                                        st.success("Skill deleted successfully!")
                                        st.rerun()

                                    except Exception as error:
                                        st.error(
                                            f"Could not delete skill: {error}"
                                        )

                            with confirm_col2:
                                if st.button(
                                    "Cancel",
                                    key=f"cancel_delete_{skill_id}",
                                    use_container_width=True,
                                ):
                                    st.session_state.pop(
                                        f"confirm_delete_skill_{skill_id}",
                                        None,
                                    )
                                    st.rerun()

                        with st.expander("Update Proficiency"):
                            with st.form(
                                f"update_skill_form_{skill_id}"
                            ):
                                updated_level = st.slider(
                                    "New Proficiency Level",
                                    min_value=1,
                                    max_value=100,
                                    value=max(1, min(100, level)),
                                    key=f"level_{skill_id}",
                                )

                                update_submitted = st.form_submit_button(
                                    "Save Changes",
                                    use_container_width=True,
                                )

                                if update_submitted:
                                    try:
                                        api.update_student_skill(
                                            skill_id=skill_id,
                                            level=int(updated_level),
                                        )
                                        st.success(
                                            f"{skill_name} updated successfully!"
                                        )
                                        st.rerun()

                                    except Exception as error:
                                        st.error(
                                            f"Could not update skill: {error}"
                                        )

        except Exception as error:
            st.error(f"Could not load skills: {error}")



# --------------------------------------------------
# CAREER EXPLORER PAGE
# --------------------------------------------------

elif page == "Career Explorer":

    st.markdown(
        '<div class="section-title">Career Explorer</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'Discover technology and analytics careers, explore their skills, '
        'and understand what each role involves.'
        '</div>',
        unsafe_allow_html=True,
    )

    career_roles = [
        {
            "name": "Data Analyst",
            "category": "Data & Analytics",
            "description": "Analyze data, prepare reports, and communicate insights to support business decisions.",
            "skills": ["SQL", "Excel", "Python", "Statistics", "Data Visualization"],
            "responsibilities": [
                "Collect and clean datasets.",
                "Analyze trends and patterns.",
                "Create dashboards and reports.",
                "Present actionable business insights.",
            ],
            "tools": "Python, Pandas, SQL, Excel, Power BI, Tableau",
        },
        {
            "name": "Data Scientist",
            "category": "Data & Analytics",
            "description": "Apply statistics and machine learning to investigate data and build predictive solutions.",
            "skills": ["Python", "Statistics", "Machine Learning", "SQL", "Data Analysis"],
            "responsibilities": [
                "Explore and preprocess datasets.",
                "Develop predictive models.",
                "Evaluate model performance.",
                "Communicate analytical findings.",
            ],
            "tools": "Python, Pandas, Scikit-learn, SQL, Jupyter",
        },
        {
            "name": "Machine Learning Engineer",
            "category": "AI & Machine Learning",
            "description": "Develop, evaluate, and deploy machine learning systems.",
            "skills": ["Python", "Machine Learning", "Model Evaluation", "APIs", "Software Engineering"],
            "responsibilities": [
                "Build machine learning pipelines.",
                "Train and evaluate models.",
                "Deploy models through APIs.",
                "Monitor model performance.",
            ],
            "tools": "Python, Scikit-learn, TensorFlow, PyTorch, FastAPI",
        },
        {
            "name": "Python Developer",
            "category": "Software Development",
            "description": "Build applications, automation tools, and backend services using Python.",
            "skills": ["Python", "OOP", "APIs", "SQL", "Testing"],
            "responsibilities": [
                "Develop Python applications.",
                "Write reusable and maintainable code.",
                "Integrate databases and APIs.",
                "Test and debug applications.",
            ],
            "tools": "Python, Django, Flask, FastAPI, SQLite",
        },
        {
            "name": "Backend Developer",
            "category": "Software Development",
            "description": "Develop server-side application logic, APIs, and database integrations.",
            "skills": ["Python", "FastAPI or Django", "SQL", "REST APIs", "Authentication"],
            "responsibilities": [
                "Develop REST APIs.",
                "Design backend application logic.",
                "Manage database operations.",
                "Implement authentication and authorization.",
            ],
            "tools": "Python, FastAPI, Django, PostgreSQL, SQLite",
        },
        {
            "name": "Data Engineer",
            "category": "Data & Analytics",
            "description": "Build data pipelines and systems that collect, transform, and store data.",
            "skills": ["Python", "SQL", "ETL", "Databases", "Data Modeling"],
            "responsibilities": [
                "Build data pipelines.",
                "Extract and transform data.",
                "Maintain data storage systems.",
                "Improve data quality and reliability.",
            ],
            "tools": "Python, SQL, Apache Airflow, Spark, Databases",
        },
        {
            "name": "AI Engineer",
            "category": "AI & Machine Learning",
            "description": "Integrate AI and machine learning capabilities into practical applications.",
            "skills": ["Python", "Machine Learning", "APIs", "Model Integration", "Software Engineering"],
            "responsibilities": [
                "Integrate AI models into applications.",
                "Build AI-powered features.",
                "Connect models with APIs.",
                "Evaluate AI application performance.",
            ],
            "tools": "Python, FastAPI, TensorFlow, PyTorch, AI APIs",
        },
        {
            "name": "Business Intelligence Analyst",
            "category": "Data & Analytics",
            "description": "Transform business data into dashboards, reports, and actionable insights.",
            "skills": ["SQL", "Data Visualization", "Reporting", "Statistics", "Business Analysis"],
            "responsibilities": [
                "Analyze business performance.",
                "Create interactive dashboards.",
                "Prepare management reports.",
                "Identify business trends.",
            ],
            "tools": "SQL, Power BI, Tableau, Excel, Python",
        },
    ]

    # Search and filters
    search_text = st.text_input(
        "Search career roles",
        placeholder="Search by career name, description, or skill...",
    )

    categories = ["All Categories"] + sorted({
        role["category"] for role in career_roles
    })

    selected_category = st.selectbox(
        "Filter by category",
        categories,
    )

    filtered_roles = [
        role for role in career_roles
        if search_text.lower() in (
            role["name"] + " " + role["description"] + " "
            + " ".join(role["skills"])
        ).lower()
        and (
            selected_category == "All Categories"
            or role["category"] == selected_category
        )
    ]

    st.caption(f"Showing {len(filtered_roles)} career paths")

    if not filtered_roles:
        st.info("No career roles match your search.")

    else:
        for start in range(0, len(filtered_roles), 2):

            role_cols = st.columns(2)

            for col, role in zip(
                role_cols,
                filtered_roles[start:start + 2],
            ):
                with col:

                    with st.container(border=True):

                        st.markdown(f"### 💼 {role['name']}")
                        st.caption(role["category"])
                        st.write(role["description"])

                        st.markdown("**Required Skills**")

                        for skill in role["skills"]:
                            st.markdown(f"- {skill}")

                        with st.expander("Explore Career Details"):

                            st.markdown("**Key Responsibilities**")

                            for responsibility in role["responsibilities"]:
                                st.markdown(f"- {responsibility}")

                            st.markdown("**Commonly Used Tools**")
                            st.write(role["tools"])

                        if st.button(
                            "Get Career Prediction",
                            key=f"explore_{role['name']}",
                            use_container_width=True,
                        ):
                            st.session_state["preferred_career"] = role["name"]
                            st.session_state["page_to_open"] = "Career Prediction"
                            st.rerun()



# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------
elif page == "About":

    st.markdown(
        '<div class="section-title">About CareerIQ</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'AI-Powered Student Career & Skill Intelligence Platform'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="glass-card">
            <h4>Our Purpose</h4>
            <p>
                CareerIQ is designed to help students explore career options
                by bringing together academic information, skills, experience,
                and machine learning-based career guidance.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### How It Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        st.markdown(
            """
            <div class="glass-card">
                <h4>1. Student Profile</h4>
                <p>Use academic and skill information from your profile.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with step2:
        st.markdown(
            """
            <div class="glass-card">
                <h4>2. ML Prediction</h4>
                <p>The trained model analyzes the submitted information.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with step3:
        st.markdown(
            """
            <div class="glass-card">
                <h4>3. Career Insight</h4>
                <p>Review the predicted career and contributing factors.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.warning(
        "Career predictions are educational guidance based on the model "
        "and submitted information. They are not guarantees of employment "
        "or career success."
    )

# --------------------------------------------------
# SKILL GAP ANALYSIS PAGE
# --------------------------------------------------
elif page == "Skill Gap Analysis":

    st.markdown(
        '<div class="section-title">Skill Gap Analysis</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'Compare your current skills with the skills expected for your '
        'target career and identify what to improve next.'
        '</div>',
        unsafe_allow_html=True,
    )

    if not token:
        st.warning(
            "Enter your JWT access token in the sidebar to load your saved skills."
        )
        st.stop()

    # --------------------------------------------------
    # CAREER REQUIREMENTS
    # Curated frontend reference values; adjust as needed.
    # --------------------------------------------------
    career_requirements = {
        "Data Analyst": {
            "Python": 65,
            "SQL": 75,
            "Statistics": 70,
            "Excel / BI Tools": 70,
            "Data Visualization": 70,
            "Communication": 65,
        },
        "Data Scientist": {
            "Python": 80,
            "SQL": 65,
            "Statistics": 85,
            "Machine Learning": 80,
            "Data Visualization": 65,
            "Problem Solving": 80,
        },
        "Machine Learning Engineer": {
            "Python": 85,
            "Machine Learning": 85,
            "Statistics": 75,
            "SQL": 55,
            "Problem Solving": 85,
            "Software Development": 75,
        },
        "Python Developer": {
            "Python": 85,
            "SQL": 65,
            "Software Development": 80,
            "Problem Solving": 75,
            "Communication": 60,
        },
        "Backend Developer": {
            "Python": 75,
            "SQL": 75,
            "Software Development": 85,
            "API Development": 80,
            "Problem Solving": 75,
        },
        "Data Engineer": {
            "Python": 75,
            "SQL": 85,
            "Database Management": 80,
            "Data Processing": 80,
            "Cloud / Big Data": 65,
        },
        "AI Engineer": {
            "Python": 85,
            "Machine Learning": 80,
            "Deep Learning": 80,
            "Statistics": 70,
            "API Development": 70,
            "Problem Solving": 80,
        },
        "BI Analyst": {
            "SQL": 80,
            "Excel / BI Tools": 85,
            "Statistics": 65,
            "Data Visualization": 80,
            "Communication": 75,
        },
    }

    selected_career = st.selectbox(
        "Choose your target career",
        list(career_requirements.keys()),
        key="skill_gap_target_career",
    )

    # --------------------------------------------------
    # LOAD SAVED SKILLS
    # --------------------------------------------------
# Always load the latest saved skills
    with st.spinner("Loading your latest saved skills..."):
        try:
            skills_response = api.get_student_skills()
            st.session_state.skill_gap_saved_skills = skills_response
            st.success("Your latest saved skills have been loaded.")

        except Exception as error:
            st.error(f"Could not load your skills: {error}")
            st.stop()

    saved_skills_response = st.session_state.skill_gap_saved_skills

    if saved_skills_response is None:
        st.info("Load your saved skills to view the analysis.")
        st.stop()

    # Normalize API response
    if isinstance(saved_skills_response, dict):
        saved_skills_list = (
            saved_skills_response.get("skills")
            or saved_skills_response.get("items")
            or []
        )
    elif isinstance(saved_skills_response, list):
        saved_skills_list = saved_skills_response
    else:
        saved_skills_list = []

    def normalize_skill_name(value):
        return (
            str(value)
            .strip()
            .lower()
            .replace("-", " ")
            .replace("_", " ")
            .replace("/", " ")
        )

    # Map saved skill names to requirement names
    skill_aliases = {
        "python": ["python", "python programming"],
        "sql": ["sql", "mysql", "database"],
        "statistics": ["statistics", "statistical analysis"],
        "machine learning": [
            "machine learning",
            "ml",
            "machine learning fundamentals",
        ],
        "communication": ["communication", "communication skills"],
        "problem solving": ["problem solving", "problem-solving"],
        "software development": [
            "software development",
            "software engineering",
            "programming",
        ],
        "api development": ["api development", "fastapi", "rest api"],
        "database management": ["database management", "database"],
        "data processing": ["data processing", "pandas"],
        "cloud big data": ["cloud", "big data", "cloud computing"],
        "excel bi tools": ["excel", "power bi", "tableau", "bi tools"],
        "data visualization": ["data visualization", "visualization", "matplotlib"],
        "deep learning": ["deep learning", "tensorflow", "pytorch"],
    }

    current_skill_scores = {}

    for skill in saved_skills_list:
        if not isinstance(skill, dict):
            continue

        raw_name = skill.get("name", "")
        normalized_name = normalize_skill_name(raw_name)

        try:
            score = int(float(skill.get("level", 0)))
            score = max(0, min(100, score))
        except (TypeError, ValueError):
            score = 0

        current_skill_scores[normalized_name] = max(
            current_skill_scores.get(normalized_name, 0),
            score,
        )

    def get_current_score(requirement_name):
        normalized_requirement = normalize_skill_name(requirement_name)

        aliases = skill_aliases.get(
            normalized_requirement,
            [normalized_requirement],
        )

        matching_scores = []

        for alias in aliases:
            normalized_alias = normalize_skill_name(alias)

            for saved_name, score in current_skill_scores.items():
                if saved_name == normalized_alias:
                    matching_scores.append(score)

        return max(matching_scores, default=0)

    # --------------------------------------------------
    # ANALYSIS
    # --------------------------------------------------
    requirements = career_requirements[selected_career]
    analysis_rows = []

    for skill_name, required_level in requirements.items():
        current_level = get_current_score(skill_name)
        gap = max(0, required_level - current_level)

        analysis_rows.append(
            {
                "Skill": skill_name,
                "Your Level": current_level,
                "Target Level": required_level,
                "Gap": gap,
                "Status": (
                    "Ready"
                    if current_level >= required_level
                    else "Needs Improvement"
                ),
            }
        )

    total_required = sum(row["Target Level"] for row in analysis_rows)
    total_current = sum(
        min(row["Your Level"], row["Target Level"])
        for row in analysis_rows
    )

    match_percentage = (
        round((total_current / total_required) * 100)
        if total_required
        else 0
    )

    ready_count = sum(
        row["Status"] == "Ready"
        for row in analysis_rows
    )

    gap_count = len(analysis_rows) - ready_count

    # --------------------------------------------------
    # SUMMARY METRICS
    # --------------------------------------------------
    st.markdown("---")
    st.markdown(f"### Readiness for {selected_career}")

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Skill Match", f"{match_percentage}%")

    with metric2:
        st.metric("Skills Meeting Target", f"{ready_count}/{len(analysis_rows)}")

    with metric3:
        st.metric("Skills to Improve", gap_count)

    st.progress(match_percentage / 100)

    if match_percentage >= 80:
        st.success("You have a strong skill match for this career path.")
    elif match_percentage >= 55:
        st.info("You have a developing skill match. Focus on the priority gaps below.")
    else:
        st.warning("Several core skills need development before you feel career-ready.")

    # --------------------------------------------------
    # SKILL-BY-SKILL COMPARISON
    # --------------------------------------------------
    st.markdown("### Skill-by-Skill Comparison")

    for row in analysis_rows:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**{row['Skill']}**")
                st.progress(min(row["Your Level"], 100) / 100)
                st.caption(
                    f"Your level: {row['Your Level']} / 100 · "
                    f"Target: {row['Target Level']} / 100"
                )

            with col2:
                if row["Status"] == "Ready":
                    st.success("Ready")
                else:
                    st.warning(f"Gap: {row['Gap']}")

    # --------------------------------------------------
    # PRIORITY RECOMMENDATIONS
    # --------------------------------------------------
    st.markdown("### Your Improvement Priorities")

    missing_skills = sorted(
        [
            row
            for row in analysis_rows
            if row["Status"] != "Ready"
        ],
        key=lambda row: row["Gap"],
        reverse=True,
    )

    if not missing_skills:
        st.success(
            "Your saved skill levels meet or exceed all targets in this reference profile."
        )
    else:
        st.markdown(
            "Start with the skills that have the largest gap. "
            "These are the biggest opportunities for improvement."
        )

        for index, row in enumerate(missing_skills[:5], start=1):
            st.markdown(
                f"**{index}. {row['Skill']}** — improve from "
                f"{row['Your Level']} to {row['Target Level']} "
                f"(gap: {row['Gap']} points)."
            )

    st.caption(
        "Note: Career requirements are illustrative reference levels, not "
        "official hiring standards. Skill levels are based on the values "
        "returned by your saved student-skills endpoint."
    )

elif page == "Learning Roadmap":

    import streamlit as st

    st.markdown("""
    <div class="page-header">
        <h1>🗺️ Learning Roadmap</h1>
        <p>Build a personalized learning plan based on your target career and current skills.</p>
    </div>
    """, unsafe_allow_html=True)

    # --------------------------------------------------
    # Career skill requirements
    # --------------------------------------------------
    CAREER_ROADMAPS = {
        "Data Analyst": {
            "SQL": 80,
            "Excel": 70,
            "Python": 65,
            "Statistics": 70,
            "Power BI": 70,
            "Data Visualization": 65,
        },
        "Data Scientist": {
            "Python": 85,
            "Statistics": 85,
            "Machine Learning": 80,
            "SQL": 70,
            "Pandas": 75,
            "Data Visualization": 65,
        },
        "Machine Learning Engineer": {
            "Python": 85,
            "Machine Learning": 85,
            "Deep Learning": 75,
            "SQL": 60,
            "Git": 65,
            "Model Deployment": 75,
        },
        "Python Developer": {
            "Python": 85,
            "SQL": 70,
            "Git": 65,
            "REST APIs": 75,
            "Django": 70,
            "Testing": 60,
        },
        "Backend Developer": {
            "Python": 75,
            "SQL": 75,
            "REST APIs": 85,
            "FastAPI": 75,
            "Git": 65,
            "Authentication": 70,
        },
        "Data Engineer": {
            "Python": 75,
            "SQL": 85,
            "ETL": 80,
            "Data Warehousing": 75,
            "Cloud": 65,
            "Apache Spark": 65,
        },
        "AI Engineer": {
            "Python": 85,
            "Machine Learning": 80,
            "Deep Learning": 80,
            "LLMs": 75,
            "REST APIs": 70,
            "Model Deployment": 75,
        },
        "BI Analyst": {
            "SQL": 80,
            "Excel": 75,
            "Power BI": 85,
            "Data Visualization": 75,
            "Statistics": 65,
            "Business Analysis": 70,
        },
    }

    # --------------------------------------------------
    # Learning content for roadmap skills
    # --------------------------------------------------
    LEARNING_CONTENT = {
        "Python": {
            "topics": ["Python fundamentals", "Functions and OOP", "File handling and modules"],
            "practice": "Solve 10 Python problems and build a small command-line application.",
        },
        "SQL": {
            "topics": ["SELECT, filtering and sorting", "JOINs and subqueries", "GROUP BY and window functions"],
            "practice": "Write SQL queries on a student, sales, or employee database.",
        },
        "Excel": {
            "topics": ["Formulas and functions", "Pivot tables", "Data cleaning and charts"],
            "practice": "Create an Excel dashboard using a small dataset.",
        },
        "Statistics": {
            "topics": ["Descriptive statistics", "Probability and distributions", "Hypothesis testing"],
            "practice": "Analyze a dataset and explain its mean, variance, and patterns.",
        },
        "Machine Learning": {
            "topics": ["Supervised learning", "Model evaluation", "Feature engineering"],
            "practice": "Train and evaluate a classification model using scikit-learn.",
        },
        "Deep Learning": {
            "topics": ["Neural network basics", "Training and validation", "CNN or sequence models"],
            "practice": "Build a small neural network project using TensorFlow or PyTorch.",
        },
        "Pandas": {
            "topics": ["DataFrames and indexing", "Data cleaning", "Grouping and merging"],
            "practice": "Clean and analyze a CSV dataset using Pandas.",
        },
        "Power BI": {
            "topics": ["Data import and transformation", "Data modeling", "DAX and dashboard design"],
            "practice": "Build an interactive dashboard with at least three visuals.",
        },
        "Data Visualization": {
            "topics": ["Choosing suitable charts", "Matplotlib or Plotly", "Communicating insights"],
            "practice": "Create a visual report that explains five insights from a dataset.",
        },
        "Git": {
            "topics": ["Repositories and commits", "Branches and merges", "GitHub workflow"],
            "practice": "Push a project to GitHub with a README and clean commit history.",
        },
        "REST APIs": {
            "topics": ["HTTP methods and status codes", "Request and response JSON", "API design"],
            "practice": "Create and test a small REST API using FastAPI.",
        },
        "FastAPI": {
            "topics": ["Routes and request models", "Validation and error handling", "API documentation"],
            "practice": "Build an API with create, read, update, and delete endpoints.",
        },
        "Django": {
            "topics": ["Models and ORM", "Views and templates", "Authentication"],
            "practice": "Build a small Django application with login and database operations.",
        },
        "Testing": {
            "topics": ["Unit testing", "Pytest basics", "Testing API endpoints"],
            "practice": "Write tests for core functions and API routes.",
        },
        "Authentication": {
            "topics": ["Authentication concepts", "JWT access tokens", "Role-based access"],
            "practice": "Add login and protected routes to a FastAPI application.",
        },
        "ETL": {
            "topics": ["Extracting data", "Transforming and validating data", "Loading into databases"],
            "practice": "Build a Python pipeline that processes a CSV and loads it into SQL.",
        },
        "Data Warehousing": {
            "topics": ["Fact and dimension tables", "Star schema", "Analytical queries"],
            "practice": "Design a simple sales data warehouse schema.",
        },
        "Cloud": {
            "topics": ["Cloud service basics", "Storage and compute", "Deployment fundamentals"],
            "practice": "Deploy a small application or data pipeline to a cloud platform.",
        },
        "Apache Spark": {
            "topics": ["Spark DataFrames", "Transformations and actions", "Distributed processing"],
            "practice": "Use PySpark to process a larger dataset and summarize results.",
        },
        "Model Deployment": {
            "topics": ["Saving models", "Serving predictions with APIs", "Monitoring basics"],
            "practice": "Deploy a trained ML model behind a FastAPI endpoint.",
        },
        "LLMs": {
            "topics": ["LLM fundamentals", "Prompt design", "Embeddings and retrieval basics"],
            "practice": "Build a small document-question-answering prototype.",
        },
        "Business Analysis": {
            "topics": ["Business metrics", "Requirement understanding", "Insight communication"],
            "practice": "Write a short business report with recommendations from data.",
        },
    }

    # --------------------------------------------------
    # Load student skills from API
    # --------------------------------------------------
    def normalize_skill_response(response):
        if isinstance(response, dict):
            for key in ("skills", "data", "items", "results"):
                if isinstance(response.get(key), list):
                    return response[key]
            return []

        if isinstance(response, list):
            return response

        return []

    def normalize_skill_name(name):
        name = str(name or "").strip().lower()
        aliases = {
            "machine learning": "machine learning",
            "ml": "machine learning",
            "powerbi": "power bi",
            "power bi": "power bi",
            "rest api": "rest apis",
            "api": "rest apis",
            "deep learning": "deep learning",
            "llm": "llms",
        }
        return aliases.get(name, name)

    def get_skill_level(skill_record):
        if not isinstance(skill_record, dict):
            return 0

        for key in ("level", "proficiency", "score", "skill_level"):
            value = skill_record.get(key)
            if value is not None:
                try:
                    value = float(value)
                    return max(0, min(100, value))
                except (ValueError, TypeError):
                    pass

        return 0

    try:
        skills_response = api.get_student_skills()
        saved_skills = normalize_skill_response(skills_response)

        student_skill_levels = {}
        for item in saved_skills:
            if not isinstance(item, dict):
                continue

            skill_name = item.get("skill_name") or item.get("name") or item.get("skill")
            if skill_name:
                student_skill_levels[normalize_skill_name(skill_name)] = get_skill_level(item)

    except Exception as e:
        st.error(f"Unable to load your saved skills: {e}")
        student_skill_levels = {}

    # --------------------------------------------------
    # Career selection and roadmap generation
    # --------------------------------------------------
    selected_career = st.selectbox(
        "Choose your target career",
        list(CAREER_ROADMAPS.keys()),
        key="roadmap_target_career"
    )

    career_requirements = CAREER_ROADMAPS[selected_career]

    skill_gaps = []
    for skill, target_level in career_requirements.items():
        current_level = student_skill_levels.get(normalize_skill_name(skill), 0)
        gap = max(0, target_level - current_level)

        if gap > 0:
            skill_gaps.append({
                "skill": skill,
                "current": current_level,
                "target": target_level,
                "gap": gap,
            })

    skill_gaps.sort(key=lambda item: item["gap"], reverse=True)

    total_skills = len(career_requirements)
    matched_skills = sum(
        1 for skill, target in career_requirements.items()
        if student_skill_levels.get(normalize_skill_name(skill), 0) >= target
    )
    readiness = round((matched_skills / total_skills) * 100) if total_skills else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Target Career", selected_career)
    col2.metric("Career Readiness", f"{readiness}%")
    col3.metric("Skills to Improve", len(skill_gaps))

    st.progress(readiness / 100)

    if not skill_gaps:
        st.success("You meet the reference skill levels for this career. Focus on projects, interview preparation, and portfolio development.")
    else:
        st.markdown("### Your Personalized Weekly Plan")
        st.caption(
            "This roadmap prioritizes the largest skill gaps first. "
            "The suggested levels are reference targets, not official hiring requirements."
        )

        # Create up to 5 weekly skill milestones
        weekly_skills = skill_gaps[:5]

        # --------------------------------------------------
        # Load saved roadmap progress
        # --------------------------------------------------
        try:
            progress_response = api.get_roadmap_progress(selected_career)

            saved_progress = progress_response.get("progress", {})

            if not isinstance(saved_progress, dict):
                saved_progress = {}

        except Exception as e:
            st.error(f"Unable to load saved roadmap progress: {e}")
            saved_progress = {}


        # Create a session-specific key using the authenticated token.
        # This prevents one logged-in account from displaying another
        # account's checkbox state in the same Streamlit session.
        token_hash = hashlib.sha256(
            token.encode("utf-8")
        ).hexdigest()[:12]


        completed_count = 0

        for week_index, gap_item in enumerate(weekly_skills, start=1):

            skill = gap_item["skill"]

            content = LEARNING_CONTENT.get(
                skill,
                {
                    "topics": [
                        f"{skill} fundamentals",
                        f"Intermediate {skill} concepts",
                        f"Practical applications of {skill}",
                    ],
                    "practice": f"Complete a small hands-on task using {skill}.",
                }
            )

            # Stable milestone identity: it does not depend on week number.
            skill_slug = re.sub(
                r"[^a-z0-9]+",
                "_",
                normalize_skill_name(skill)
            ).strip("_")

            career_slug = re.sub(
                r"[^a-z0-9]+",
                "_",
                selected_career.lower()
            ).strip("_")

            milestone_key = f"skill:{skill_slug}"

            task_key = (
                f"roadmap_done_{token_hash}_"
                f"{career_slug}_{skill_slug}"
            )

            # Initialize the checkbox from the database only once.
            # On subsequent Streamlit reruns, preserve the user's current
            # checkbox state so that a new click is not overwritten.
            if task_key not in st.session_state:
                st.session_state[task_key] = bool(
                    saved_progress.get(milestone_key, False)
                )

            with st.expander(
                f"Week {week_index}: Improve {skill}",
                expanded=(week_index == 1)
            ):

                st.markdown(
                    f"**Current level:** {gap_item['current']:.0f}/100  \n"
                    f"**Target level:** {gap_item['target']}/100"
                )

                st.markdown("**Learning topics**")

                for topic in content["topics"]:
                    st.write(f"- {topic}")

                st.markdown("**Practice task**")
                st.write(content["practice"])

                st.markdown("**Weekly completion checklist**")

                is_completed = st.checkbox(
                    f"I completed the Week {week_index} learning tasks",
                    key=task_key,
                )

                # Save only when the checkbox differs from the database.
                database_value = bool(
                    saved_progress.get(milestone_key, False)
                )

                if is_completed != database_value:
                    try:
                        api.update_roadmap_progress(
                            career_name=selected_career,
                            milestone_key=milestone_key,
                            completed=is_completed,
                        )

                        # Update the local copy so the same change is not
                        # unnecessarily sent again during this execution.
                        saved_progress[milestone_key] = is_completed

                        st.toast("Roadmap progress saved successfully.")

                    except Exception as e:
                        st.error(
                            f"Could not save progress for {skill}: {e}"
                        )

                if is_completed:
                    completed_count += 1


        # --------------------------------------------------
        # Roadmap completion summary
        # --------------------------------------------------
        total_milestones = len(weekly_skills)

        completion_percentage = (
            round((completed_count / total_milestones) * 100)
            if total_milestones
            else 0
        )

        st.markdown("### Your Roadmap Progress")

        progress_col1, progress_col2 = st.columns(2)

        progress_col1.metric(
            "Completed Milestones",
            f"{completed_count}/{total_milestones}"
        )

        progress_col2.metric(
            "Completion",
            f"{completion_percentage}%"
        )

        st.progress(completion_percentage / 100)

        if completion_percentage == 100 and total_milestones > 0:
            st.success(
                "Excellent! You have completed all the learning milestones "
                "for this roadmap."
            )
        elif completed_count > 0:
            st.info(
                "Good progress! Continue completing the remaining milestones."
            )
        else:
            st.caption(
                "Start learning and mark each weekly milestone as complete."
            )


        st.markdown("### Final Portfolio Project")
        project_suggestions = {
            "Data Analyst": "Create an end-to-end analytics dashboard using SQL, Excel or Power BI, and a real dataset.",
            "Data Scientist": "Build a predictive analytics project with data cleaning, model evaluation, and clear insights.",
            "Machine Learning Engineer": "Train a model, serve it through FastAPI, and document deployment steps.",
            "Python Developer": "Build a Python application with database integration, API endpoints, and automated tests.",
            "Backend Developer": "Develop a REST API with authentication, database models, validation, and tests.",
            "Data Engineer": "Build an ETL pipeline that transforms raw data and loads it into an analytical database.",
            "AI Engineer": "Build an AI application that integrates a model or LLM with an API and a usable interface.",
            "BI Analyst": "Create a business dashboard with KPIs, interactive filters, and written recommendations.",
        }

        st.info(project_suggestions.get(selected_career, "Build a portfolio project demonstrating your target skills."))

    st.markdown("""
    <div class="info-card">
        <h4>💡 How to use this roadmap</h4>
        <p>Study the topics, complete the practice task, and mark the week as complete.
        Revisit your Skill Gap Analysis as your skill levels improve.</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# CAREER PREDICTION PAGE
# --------------------------------------------------
elif page == "Career Prediction":

    st.markdown(
        '<div class="section-title">Career Prediction</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-subtitle">'
        'Load your saved profile and skills, review the values, '
        'and generate your career prediction.'
        '</div>',
        unsafe_allow_html=True,
    )

    if not token:
        st.warning(
            "Enter your JWT access token in the sidebar to load "
            "your profile and saved skills."
        )
        st.stop()

    # ----------------------------------------------
    # LOAD PROFILE AND SKILLS
    # ----------------------------------------------
    load_col1, load_col2 = st.columns([3, 1])

    with load_col1:
        st.markdown(
            "**Your saved student information**  \n"
            "Load your details from the backend before predicting."
        )

    with load_col2:
        load_profile_clicked = st.button(
            "↻ Load My Profile",
            use_container_width=True,
        )

    if "career_profile_data" not in st.session_state:
        st.session_state.career_profile_data = None

    if "career_skills_data" not in st.session_state:
        st.session_state.career_skills_data = None

    if load_profile_clicked or (
        st.session_state.career_profile_data is None
    ):
        with st.spinner("Loading your profile and skills..."):
            try:
                profile_response = api.get_student_profile()
                skills_response = api.get_student_skills()

                st.session_state.career_profile_data = profile_response
                st.session_state.career_skills_data = skills_response
                # Reset prediction form widgets so refreshed backend values appear.
                for key in [
                    "career_cgpa",
                    "career_projects",
                    "career_certifications",
                    "career_internship",
                    "career_python",
                    "career_sql",
                    "career_statistics",
                    "career_machine_learning",
                    "career_communication",
                    "career_aptitude",
                    "career_problem_solving",
                ]:
                    st.session_state.pop(key, None)

                st.success("Your profile and skills have been loaded.")

            except requests.exceptions.HTTPError as error:
                status_code = (
                    error.response.status_code
                    if error.response is not None
                    else None
                )

                if status_code == 404:
                    st.error(
                        "Student profile not found. Please complete "
                        "your profile in the Student Profile section."
                    )
                elif status_code == 401:
                    st.error(
                        "Your access token is invalid or expired. "
                        "Please log in again and use a fresh token."
                    )
                else:
                    st.error(f"Could not load profile: {error}")

            except requests.exceptions.RequestException as error:
                st.error(
                    "Could not connect to the backend. "
                    f"Check the API URL and server status. Details: {error}"
                )

    profile = st.session_state.career_profile_data
    saved_skills = st.session_state.career_skills_data

    if profile is None or saved_skills is None:
        st.info("Load your profile to continue.")
        st.stop()

    # ----------------------------------------------
    # NORMALIZE SKILL RESPONSE
    # ----------------------------------------------
    if isinstance(saved_skills, dict):
        skills_list = (
            saved_skills.get("skills")
            or saved_skills.get("items")
            or []
        )
    elif isinstance(saved_skills, list):
        skills_list = saved_skills
    else:
        skills_list = []

    def normalize_name(value):
        return (
            str(value)
            .strip()
            .lower()
            .replace("-", " ")
            .replace("_", " ")
        )

    def find_skill_score(skill_names):
        wanted_names = {
            normalize_name(name)
            for name in skill_names
        }

        for skill in skills_list:
            skill_name = normalize_name(skill.get("name", ""))

            if skill_name in wanted_names:
                try:
                    return int(skill.get("level", 0))
                except (TypeError, ValueError):
                    return 0

        return 0

    # Technical scores come from StudentSkill.level (1–100).
    python_default = find_skill_score(["Python", "Python Programming"])
    sql_default = find_skill_score(["SQL", "MySQL", "Database"])
    statistics_default = find_skill_score(
        ["Statistics", "Statistical Analysis"]
    )
    ml_default = find_skill_score(
        ["Machine Learning", "ML", "Machine Learning Fundamentals"]
    )

    # Profile assessment scores may be null if the student has not
    # completed the relevant assessment.
    def profile_score(field, fallback=50):
        value = profile.get(field)

        if value is None:
            return fallback

        try:
            return max(0, min(100, int(float(value))))
        except (TypeError, ValueError):
            return fallback

    def profile_number(field, fallback=0):
        value = profile.get(field)

        if value is None:
            return fallback

        try:
            return float(value)
        except (TypeError, ValueError):
            return fallback

    cgpa_default = profile_number("cgpa", 0.0)
    communication_default = profile_score("communication_score")
    aptitude_default = profile_score("aptitude_score")
    problem_solving_default = profile_score("problem_solving_score")

    # Project/certification/internship counts are currently editable
    # because the profile and skills endpoints do not return these counts.
    st.markdown("---")

    # ----------------------------------------------
    # PROFILE SUMMARY
    # ----------------------------------------------
    st.markdown("#### 👤 Loaded Profile")

    profile_col1, profile_col2, profile_col3 = st.columns(3)

    with profile_col1:
        st.metric(
            "Student",
            profile.get("name") or "Name not provided",
        )

    with profile_col2:
        st.metric(
            "Education",
            profile.get("degree") or profile.get("education") or "Not provided",
        )

    with profile_col3:
        st.metric(
            "CGPA",
            f"{cgpa_default:.2f}" if cgpa_default else "Not provided",
        )

    st.caption(
        "Scores not recorded in your profile are initialized to 50 for "
        "review. Technical skills without a saved skill record start at 0. "
        "You can adjust the values before predicting."
    )

    # ----------------------------------------------
    # PREDICTION INPUT FORM
    # ----------------------------------------------
    with st.form("career_prediction_form"):

        st.markdown("#### 🎓 Academic & Experience Profile")

        academic_col1, academic_col2 = st.columns(2)

        with academic_col1:
            cgpa = st.number_input(
                "CGPA",
                min_value=0.0,
                max_value=10.0,
                value=float(cgpa_default),
                step=0.1,
                key="career_cgpa",
            )

            projects = st.number_input(
                "Completed Projects",
                min_value=0,
                max_value=100,
                value=0,
                step=1,
                key="career_projects",
            )

        with academic_col2:
            certifications = st.number_input(
                "Certifications",
                min_value=0,
                max_value=100,
                value=0,
                step=1,
                key="career_certifications",
            )

            internship = st.selectbox(
                "Internship Experience",
                options=[0, 1],
                index=0,
                format_func=lambda value: "Yes" if value == 1 else "No",
                key="career_internship",
            )

        st.markdown("---")
        st.markdown("#### 💻 Technical Skills")

        skill_col1, skill_col2 = st.columns(2)

        with skill_col1:
            python = st.slider(
                "Python",
                0,
                100,
                value=int(python_default),
                key="career_python",
            )

            sql = st.slider(
                "SQL",
                0,
                100,
                value=int(sql_default),
                key="career_sql",
            )

        with skill_col2:
            statistics = st.slider(
                "Statistics",
                0,
                100,
                value=int(statistics_default),
                key="career_statistics",
            )

            machine_learning = st.slider(
                "Machine Learning",
                0,
                100,
                value=int(ml_default),
                key="career_machine_learning",
            )

        st.markdown("---")
        st.markdown("#### 🧠 Assessment Scores")

        assessment_col1, assessment_col2 = st.columns(2)

        with assessment_col1:
            communication = st.slider(
                "Communication",
                0,
                100,
                value=int(communication_default),
                key="career_communication",
            )

            aptitude = st.slider(
                "Aptitude",
                0,
                100,
                value=int(aptitude_default),
                key="career_aptitude",
            )

        with assessment_col2:
            problem_solving = st.slider(
                "Problem Solving",
                0,
                100,
                value=int(problem_solving_default),
                key="career_problem_solving",
            )

        submitted = st.form_submit_button(
            "✨ Predict My Career",
            use_container_width=True,
        )

    # ----------------------------------------------
    # PREDICT
    # ----------------------------------------------
    if submitted:

        student_data = {
            "cgpa": cgpa,
            "python": python,
            "sql": sql,
            "statistics": statistics,
            "machine_learning": machine_learning,
            "communication": communication,
            "aptitude": aptitude,
            "problem_solving": problem_solving,
            "projects": projects,
            "certifications": certifications,
            "internship": internship,
        }

        with st.spinner("Analyzing your profile with the ML model..."):
            try:
                result = api.predict_career(student_data)

                predicted_career = result.get(
                    "predicted_career",
                    "Prediction unavailable",
                )

                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">
                            Your predicted career path
                        </div>
                        <div class="result-career">
                            {predicted_career}
                        </div>
                        <div class="result-caption">
                            This result is generated by the trained machine
                            learning model using your saved profile, skills,
                            and reviewed inputs. Treat it as career guidance,
                            not a guaranteed outcome.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # ----------------------------------------------
                # MODEL EXPLANATION
                # ----------------------------------------------
                explanation = result.get("explanation", {})
                top_factors = explanation.get("top_factors", [])

                st.markdown("#### 🔎 What influenced this prediction?")

                st.caption(
                    "These are the strongest model contributions for "
                    "the predicted career. Positive contributions support "
                    "the predicted class; negative contributions weigh "
                    "against it. They are not causal explanations or "
                    "probability percentages."
                )

                if top_factors:
                    factors_df = pd.DataFrame(top_factors)

                    factors_df["feature"] = (
                        factors_df["feature"]
                        .str.replace("_", " ")
                        .str.replace(r"\b\w", lambda match: match.group(0).upper(), regex=True)
                    )

                    factors_df["Direction"] = factors_df["direction"].map(
                        {
                            "positive": "Supports prediction",
                            "negative": "Against prediction",
                        }
                    )

                    factors_df = factors_df.rename(
                        columns={
                            "feature": "Factor",
                            "contribution": "Contribution",
                        }
                    )

                    st.dataframe(
                        factors_df[
                            ["Factor", "feature_value", "Contribution", "Direction"]
                        ].rename(
                            columns={"feature_value": "Student Feature Value"}
                        ).round({
                            "Student Feature Value": 2,
                            "Contribution": 4,
                        }),
                        use_container_width=True,
                        hide_index=True,
                    )


                else:
                    st.info(
                        "The model did not return feature contribution details."
                    )
                if top_factors:
                    chart_df = pd.DataFrame(top_factors).copy()

                    chart_df["feature"] = (
                        chart_df["feature"]
                        .str.replace("_", " ")
                        .str.title()
                    )

                    chart_df = chart_df.sort_values(
                        by="contribution",
                        key=lambda values: values.abs(),
                        ascending=True,
                    )

                    st.subheader("Feature Contribution Analysis")

                    st.bar_chart(
                        chart_df.set_index("feature")["contribution"],
                        horizontal=True,
                    )
                # STUDENT STRENGTHS
                st.subheader("Your Strengths")

                strengths = explanation.get("strengths", [])

                if strengths:
                    for strength in strengths:
                        st.success(f"✓ {strength}")
                else:
                    st.info("No specific strengths identified.")

                # IMPROVEMENT SUGGESTIONS
                st.subheader("Areas for Improvement")

                suggestions = explanation.get("improvement_suggestions", [])

                if suggestions:
                    for suggestion in suggestions:
                        st.warning(f"💡 {suggestion}")
                else:
                    st.info("No improvement suggestions available.")
                    
                st.success("Prediction completed successfully.")

            except Exception as error:
                st.error(f"Could not get prediction: {error}")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    """
    <div class="footer">
        CareerIQ • AI-Powered Student Career & Skill Intelligence Platform
        <br>
        ML predictions are guidance only and are not a guarantee of career outcomes.
    </div>
    """,
    unsafe_allow_html=True,
)