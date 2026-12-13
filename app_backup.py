import streamlit as st

st.set_page_config(
    page_title="EduPath AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "profile_generated" not in st.session_state:
    st.session_state.profile_generated = False

if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = {}

# ---------------- HEADER ----------------

st.title("🎓 EduPath AI")
st.subheader("Your Future, Intelligently Planned")

st.write(
    "Discover your career path and build "
    "your personalized learning roadmap."
)

st.divider()

# ---------------- CAREER ROADMAP DATA ----------------

roadmaps = {
    "AI Engineer": {
        "skills": [
            "Python Programming", "Mathematics", "NumPy",
            "Pandas", "Machine Learning", "Deep Learning",
            "Natural Language Processing", "Generative AI"
        ],
        "projects": [
            "Python Calculator",
            "Student Performance Prediction",
            "AI Career Recommendation System",
            "AI Chatbot"
        ],
        "days": [
            "Install Python and VS Code",
            "Learn Python Variables",
            "Learn Data Types",
            "Practice Input and Output",
            "Learn Operators",
            "Learn If-Else Conditions",
            "Practice Python Basics",
            "Learn For Loops",
            "Learn While Loops",
            "Learn Strings",
            "Learn Lists",
            "Learn Tuples and Sets",
            "Learn Dictionaries",
            "Build a Python Mini Project",
            "Learn Python Functions",
            "Learn Modules",
            "Learn File Handling",
            "Learn Exception Handling",
            "Learn Classes and Objects",
            "Practice Object-Oriented Programming",
            "Build a Student Management Project",
            "Learn Mathematics for AI",
            "Learn Statistics Basics",
            "Start NumPy",
            "Practice Pandas",
            "Learn Data Visualization",
            "Understand Machine Learning",
            "Learn Linear Regression",
            "Learn Classification",
            "Build a Machine Learning Project"
        ]
    },

    "Data Analyst": {
        "skills": [
            "Python", "Excel", "SQL", "NumPy",
            "Pandas", "Power BI", "Data Visualization"
        ],
        "projects": [
            "Student Performance Analysis",
            "Sales Dashboard",
            "Customer Data Analysis"
        ],
        "days": [
            "Learn Excel basics",
            "Practice Excel formulas",
            "Learn Python basics",
            "Learn Python lists",
            "Learn Python dictionaries",
            "Start SQL basics",
            "Practice SQL queries",
            "Learn SELECT and WHERE",
            "Learn GROUP BY",
            "Practice SQL",
            "Start NumPy",
            "Start Pandas",
            "Learn DataFrames",
            "Practice data cleaning",
            "Learn data visualization",
            "Start Matplotlib",
            "Create simple charts",
            "Analyze a sample dataset",
            "Learn statistics basics",
            "Practice averages and percentages",
            "Start Power BI",
            "Create a dashboard",
            "Learn filters and charts",
            "Build a sales dashboard",
            "Analyze student data",
            "Practice presenting insights",
            "Improve your dashboard",
            "Prepare project documentation",
            "Review your skills",
            "Build a final data analysis project"
        ]
    },

    "Software Developer": {
        "skills": [
            "Python", "Java", "HTML", "CSS",
            "JavaScript", "Git", "Problem Solving"
        ],
        "projects": [
            "Calculator App",
            "Student Management System",
            "Personal Portfolio Website"
        ],
        "days": [
            "Learn programming basics",
            "Learn Python variables",
            "Practice conditions",
            "Practice loops",
            "Learn strings",
            "Learn lists",
            "Build a calculator",
            "Learn functions",
            "Learn dictionaries",
            "Learn file handling",
            "Learn OOP basics",
            "Practice classes",
            "Learn HTML",
            "Practice HTML forms",
            "Learn CSS",
            "Style a webpage",
            "Learn JavaScript basics",
            "Practice JavaScript",
            "Understand Git",
            "Create a Git repository",
            "Learn debugging",
            "Practice problem solving",
            "Build a simple website",
            "Build a portfolio",
            "Learn application design",
            "Practice testing",
            "Improve your application",
            "Write documentation",
            "Review your code",
            "Build a final software project"
        ]
    },

    "UI/UX Designer": {
        "skills": [
            "Figma", "Design Thinking", "Wireframing",
            "Prototyping", "Typography", "Color Theory"
        ],
        "projects": [
            "Mobile App Design",
            "College Website Design",
            "Food Delivery App Prototype"
        ],
        "days": [
            "Understand UI and UX",
            "Learn design principles",
            "Study color theory",
            "Learn typography",
            "Explore Figma",
            "Practice Figma tools",
            "Create a simple design",
            "Learn wireframing",
            "Draw app wireframes",
            "Study user research",
            "Understand user needs",
            "Learn user flows",
            "Design a login screen",
            "Design a home screen",
            "Learn components",
            "Practice layouts",
            "Learn prototyping",
            "Create a clickable prototype",
            "Study accessibility",
            "Improve your design",
            "Design a mobile app",
            "Create a website layout",
            "Practice responsive design",
            "Collect feedback",
            "Improve your prototype",
            "Prepare a design case study",
            "Create a portfolio",
            "Review your designs",
            "Present your design",
            "Complete a final UI/UX project"
        ]
    },

    "Cyber Security Specialist": {
        "skills": [
            "Python", "Networking", "Linux Basics",
            "Cyber Security Fundamentals", "Web Security",
            "Security Awareness"
        ],
        "projects": [
            "Password Strength Checker",
            "Security Awareness Website",
            "Log Analysis Dashboard"
        ],
        "days": [
            "Understand cyber security",
            "Learn computer basics",
            "Understand operating systems",
            "Learn networking basics",
            "Understand IP addresses",
            "Learn DNS and HTTP",
            "Practice networking concepts",
            "Explore Linux basics",
            "Learn Linux commands",
            "Understand files and permissions",
            "Learn Python basics",
            "Practice Python conditions",
            "Learn Python loops",
            "Build a simple Python program",
            "Understand web security concepts",
            "Learn authentication basics",
            "Understand password safety",
            "Learn encryption concepts",
            "Study safe browsing",
            "Understand security awareness",
            "Learn log files",
            "Practice reading sample logs",
            "Understand common vulnerabilities",
            "Study secure coding",
            "Learn backup concepts",
            "Explore security tools safely",
            "Build a password strength checker",
            "Document your project",
            "Review security concepts",
            "Build a final security awareness project"
        ]
    },

    "Electrical Electronics Engineer": {
        "skills": [
            "Basic Electronics", "Circuit Theory",
            "Digital Electronics", "C Programming",
            "Python", "Microcontrollers", "Embedded Systems"
        ],
        "projects": [
            "LED Control Project",
            "Temperature Monitoring System",
            "Smart Home Prototype"
        ],
        "days": [
            "Learn electrical basics",
            "Understand voltage",
            "Understand current",
            "Learn resistance",
            "Study Ohm's Law",
            "Practice simple circuit theory",
            "Learn electronic components",
            "Understand resistors",
            "Understand capacitors",
            "Learn diodes",
            "Study transistors",
            "Learn digital electronics",
            "Understand logic gates",
            "Practice Boolean algebra",
            "Start C programming",
            "Learn C variables",
            "Practice C conditions",
            "Learn C loops",
            "Start Python basics",
            "Practice Python programs",
            "Understand microcontrollers",
            "Learn embedded systems",
            "Study sensors",
            "Understand actuators",
            "Learn circuit simulation concepts",
            "Plan an electronics project",
            "Build a simple prototype",
            "Test your project",
            "Document your project",
            "Complete a final electronics project"
        ]
    }
}

# ---------------- STUDENT PROFILE ----------------

st.header("👨‍🎓 Student Profile")

with st.form("student_profile_form"):

    name = st.text_input("Enter your name")

    education = st.selectbox(
        "Select your education",
        [
            "School Student",
            "Diploma",
            "B.Sc",
            "B.Tech",
            "M.Tech",
            "Other"
        ]
    )

    interests = st.multiselect(
        "Choose your interests",
        [
            "Technology",
            "Mathematics",
            "Business",
            "Design",
            "Science",
            "Communication",
            "Fashion"
        ]
    )

    skills = st.multiselect(
        "Your current skills",
        [
            "Python",
            "Excel",
            "Java",
            "Communication",
            "HTML",
            "Problem Solving",
            "Creative Thinking"
        ]
    )

    career = st.selectbox(
        "Your dream career",
        list(roadmaps.keys())
    )

    submitted = st.form_submit_button(
        "Generate My Career Profile"
    )

if submitted:

    if name.strip() and interests:

        st.session_state.profile_generated = True
        st.session_state.student_name = name.strip()
        st.session_state.education = education
        st.session_state.interests = interests
        st.session_state.skills = skills
        st.session_state.career = career

    else:
        st.warning(
            "Please enter your name and select your interests."
        )

# ---------------- DISPLAY PROFILE ----------------

if st.session_state.profile_generated:

    selected_career = st.session_state.career
    roadmap = roadmaps[selected_career]

    st.divider()

    st.header("👨‍🎓 Your Career Profile")

    st.success(
        f"Welcome, {st.session_state.student_name}!"
    )

    st.write("**Education:**", st.session_state.education)

    st.write(
        "**Interests:**",
        ", ".join(st.session_state.interests)
    )

    st.write(
        "**Current Skills:**",
        ", ".join(st.session_state.skills)
        if st.session_state.skills else "Not added yet"
    )

    st.write("**Career Goal:**", selected_career)

    st.divider()

    # ---------------- SKILLS ----------------

    st.header("🚀 Your Personalized Career Roadmap")

    st.subheader("📚 Skills to Learn")

    for skill in roadmap["skills"]:
        st.write("✅", skill)

    # ---------------- PROJECTS ----------------

    st.subheader("💡 Recommended Projects")

    for project in roadmap["projects"]:
        st.write("🔹", project)

    st.divider()

    # ---------------- DAILY PLAN ----------------

    st.header("📅 Your 30-Day Learning Plan")

    st.write(
        "Complete each daily task and track your learning progress."
    )

    completed = 0

    for index, task in enumerate(roadmap["days"]):

        day_number = index + 1

        task_key = f"{selected_career}_day_{day_number}"

        is_done = st.checkbox(
            f"Day {day_number}: {task}",
            key=task_key
        )

        if is_done:
            completed += 1

    # ---------------- PROGRESS ----------------

    total_days = len(roadmap["days"])

    progress = completed / total_days

    st.divider()

    st.subheader("📊 Your Learning Progress")

    st.progress(progress)

    st.write(
        f"Completed: {completed} / {total_days} days"
    )

    st.write(
        f"Progress: {progress * 100:.0f}%"
    )

    if completed == total_days:
        st.balloons()
        st.success(
            "Congratulations! You completed your career roadmap!"
        )

else:

    st.info(
        "Fill in your student profile and click "
        "'Generate My Career Profile' to view your roadmap."
    )
  # ---------------- MODERN AI DASHBOARD DESIGN ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0B1020, #111A32);
    color: #FFFFFF;
}

/* Main headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* Paragraphs */
p, label, .stMarkdown {
    color: #D6DEF5;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #10182B;
    border-right: 1px solid #263454;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #6366F1, #9333EA);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4F46E5, #7E22CE);
    border: none;
}

/* Input fields */
.stTextInput input,
.stSelectbox div,
.stMultiSelect div {
    border-radius: 8px;
}

/* Cards */
[data-testid="stMetric"] {
    background: #182541;
    padding: 20px;
    border: 1px solid #33446B;
    border-radius: 15px;
}

/* Divider */
hr {
    border-color: #293957;
}

</style>
""", unsafe_allow_html=True)  
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1020, #111A32);
    color: white;
}
h1, h2, h3 {
    color: white !important;
}
[data-testid="stSidebar"] {
    background: #10182B;
}
.stButton > button {
    background: linear-gradient(90deg, #6366F1, #9333EA);
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)# ---------------- DASHBOARD HOME ----------------

st.sidebar.title("🎓 EduPath AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "👨‍🎓 Student Profile",
        "🚀 Career Roadmap",
        "📊 Learning Progress"
    ]
)

if page == "🏠 Dashboard":

    st.title("🚀 Welcome to EduPath AI")

    st.write(
        "Your personal AI-powered education and career planner."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Career Options", "6")

    with col2:
        st.metric("Learning Plan", "30 Days")

    with col3:
        st.metric("Platform", "EduPath AI")

    st.divider()

    st.subheader("✨ Explore Your Future")

    st.info(
        "Create your student profile to explore "
        "career roadmaps and learning plans."
    )
    if page == "🏠 Dashboard":
        elif page == "👨‍🎓 Student Profile":

    st.header("👨‍🎓 Student Profile")
elif page == "🚀 Career Roadmap":

    st.header("🚀 Your Career Roadmap")
elif page == "📊 Learning Progress":

    st.header("📊 Your Learning Progress")