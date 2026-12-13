import streamlit as st


st.set_page_config(
    page_title="EduPath AI",
    page_icon=":material/school:",
    layout="wide",
)

if "profile_generated" not in st.session_state:
    st.session_state.profile_generated = False

if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = {}

page = st.navigation(
    [
        st.Page(
            "app_pages/home.py",
            title="Dashboard",
            icon=":material/dashboard:",
            help="View the EduPath AI overview and available learning plans.",
        ),
        st.Page(
            "app_pages/profile.py",
            title="Student profile",
            icon=":material/person:",
            help="Enter your education, interests, skills, and career goal.",
        ),
        st.Page(
            "app_pages/roadmap.py",
            title="Career roadmap",
            icon=":material/route:",
            help="Explore the skills and projects recommended for your career.",
        ),
        st.Page(
            "app_pages/progress.py",
            title="Learning progress",
            icon=":material/progress_activity:",
            help="Follow the 30-day plan and track completed learning tasks.",
        ),
    ],
    position="sidebar",
)

page.run()

