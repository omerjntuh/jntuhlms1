import streamlit as st
import json
import requests
import pandas as pd
from typing import Optional, Tuple, Dict, Any, List

st.set_page_config(
    page_title="JNTU EduAssist AI",
    page_icon="🎓",
    layout="wide"
)

DARK_THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg-primary: #121212;
    --bg-secondary: #1e1e1e;
    --bg-tertiary: #2d2d2d;
    --text-primary: #eeeeee;
    --text-secondary: #b3b3b3;
    --accent-blue: #4a9eff;
    --accent-green: #4caf50;
    --accent-orange: #ff9800;
}

.stApp {
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
}

.main-header {
    text-align: center;
    padding: 1.5rem;
    background: linear-gradient(135deg, #1a237e 0%, #283593 50%, #3949ab 100%);
    color: white;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    font-family: 'Neue Haas Grotesk Display', 'Inter', -apple-system, sans-serif;
}

.main-header h1 {
    font-family: 'Neue Haas Grotesk Display', 'Inter', -apple-system, sans-serif;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

h1, h2, h3, h4, h5, h6 {
    font-family: 'Neue Haas Grotesk Display', 'Inter', -apple-system, sans-serif !important;
    color: var(--text-primary) !important;
}

.subject-card {
    background: var(--bg-secondary);
    padding: 1rem;
    border-radius: 10px;
    margin: 0.5rem 0;
    border: 1px solid var(--bg-tertiary);
    color: var(--text-primary);
}

.subject-card h4 {
    color: var(--accent-blue) !important;
    margin-bottom: 0.5rem;
}

.link-button {
    display: inline-block;
    padding: 0.5rem 1rem;
    background: var(--accent-blue);
    color: white;
    border-radius: 6px;
    text-decoration: none;
    margin: 0.25rem;
    transition: background 0.2s;
}

.link-button:hover {
    background: #3d8ae0;
}

.language-badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 15px;
    font-size: 0.85rem;
    margin: 0.25rem;
}

.language-active {
    background: var(--accent-green);
    color: white;
}

.language-coming {
    background: var(--bg-tertiary);
    color: var(--text-secondary);
}

.branch-tooltip {
    position: relative;
    display: inline-block;
    cursor: help;
    border-bottom: 1px dotted var(--accent-blue);
}

.branch-tooltip .tooltip-text {
    visibility: hidden;
    background-color: var(--bg-tertiary);
    color: var(--text-primary);
    text-align: center;
    padding: 5px 10px;
    border-radius: 6px;
    position: absolute;
    z-index: 1;
    bottom: 125%;
    left: 50%;
    transform: translateX(-50%);
    white-space: nowrap;
    font-size: 0.85rem;
    box-shadow: 0 2px 10px rgba(0,0,0,0.3);
}

.branch-tooltip:hover .tooltip-text {
    visibility: visible;
}

.results-card {
    background: linear-gradient(135deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid var(--accent-blue);
    margin: 1rem 0;
}

.practice-btn {
    background: linear-gradient(135deg, var(--accent-orange) 0%, #f57c00 100%);
    color: white;
    padding: 0.75rem 1.5rem;
    border-radius: 8px;
    border: none;
    cursor: pointer;
    font-weight: 600;
    transition: transform 0.2s;
}

.practice-btn:hover {
    transform: scale(1.02);
}

div[data-testid="stSidebar"] {
    background-color: var(--bg-secondary) !important;
}

div[data-testid="stSidebar"] * {
    color: var(--text-primary) !important;
}

.stSelectbox label, .stRadio label, .stTextInput label {
    color: var(--text-primary) !important;
}

.stButton button {
    background: var(--accent-blue) !important;
    color: white !important;
    border: none !important;
}

.stButton button:hover {
    background: #3d8ae0 !important;
}

div[data-testid="stChatMessage"] {
    background: var(--bg-secondary) !important;
    border-radius: 10px;
    padding: 1rem;
    margin: 0.5rem 0;
}
</style>
"""

@st.cache_data
def load_courses() -> Dict:
    try:
        with open('courses.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("courses.json not found. Please ensure the file exists.")
        return {"courses": {}}
    except json.JSONDecodeError:
        st.error("Invalid JSON format in courses.json")
        return {"courses": {}}

@st.cache_data
def load_knowledge_base() -> Dict:
    try:
        with open('knowledge_base.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}

def get_degree_options(courses: Dict) -> Dict[str, str]:
    degree_data = courses.get("courses", {})
    return {key: data.get("name", key) for key, data in degree_data.items()}

def get_branch_options(courses: Dict, degree: str) -> Dict[str, Dict]:
    if not degree:
        return {}
    branch_data = courses.get("courses", {}).get(degree, {}).get("branches", {})
    return {key: {"name": data.get("name", key), "abbreviation": data.get("abbreviation", key.upper())} for key, data in branch_data.items()}

def get_year_options(courses: Dict, degree: str, branch: str) -> Dict[str, str]:
    if not degree or not branch:
        return {}
    year_data = courses.get("courses", {}).get(degree, {}).get("branches", {}).get(branch, {}).get("years", {})
    return {key: data.get("name", key) for key, data in year_data.items()}

def get_semester_options(courses: Dict, degree: str, branch: str, year: str) -> Dict[str, str]:
    if not degree or not branch or not year:
        return {}
    sem_data = courses.get("courses", {}).get(degree, {}).get("branches", {}).get(branch, {}).get("years", {}).get(year, {}).get("semesters", {})
    return {key: data.get("name", key) for key, data in sem_data.items()}

def get_subjects(courses: Dict, degree: str, branch: str, year: str, semester: str) -> Dict:
    if not all([degree, branch, year, semester]):
        return {}
    return courses.get("courses", {}).get(degree, {}).get("branches", {}).get(branch, {}).get("years", {}).get(year, {}).get("semesters", {}).get(semester, {}).get("subjects", {})

def fetch_jntuh_results(hall_ticket: str) -> Dict:
    try:
        api_url = f"https://jntuhresults.dhethi.com/api/getAcademicResult?rollNumber={hall_ticket}"
        response = requests.get(api_url, timeout=30, allow_redirects=True)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success" and data.get("message") == "Your roll number has been queued.":
                return {"queued": True, "message": "Your roll number has been queued for processing. Please try again in a few seconds."}
            return {"success": True, "data": data}
        else:
            return {"error": f"Unable to fetch results. Status: {response.status_code}"}
    except requests.exceptions.Timeout:
        return {"error": "Request timed out. Please try again."}
    except requests.exceptions.RequestException as e:
        return {"error": f"Network error: {str(e)}"}
    except Exception as e:
        return {"error": f"An error occurred: {str(e)}"}

def generate_practice_questions(subject: str, topic: str) -> List[str]:
    questions = {
        "python_programming": {
            "default": [
                "What is the difference between a list and a tuple in Python?",
                "Explain the concept of list comprehension with an example.",
                "What are decorators in Python and how do they work?",
                "Write a program to check if a number is prime.",
                "Explain the difference between shallow copy and deep copy."
            ],
            "loops": [
                "What is the difference between for and while loops?",
                "How do you use break and continue statements?",
                "Write a program to print Fibonacci series using loops.",
                "Explain nested loops with an example.",
                "What is an infinite loop and how to avoid it?"
            ],
            "oop": [
                "What are the four pillars of OOP?",
                "Explain inheritance with an example.",
                "What is polymorphism in Python?",
                "Difference between class variables and instance variables?",
                "What is method overriding?"
            ]
        },
        "data_structures": {
            "default": [
                "What is the difference between an array and a linked list?",
                "Explain the time complexity of different sorting algorithms.",
                "What is a binary search tree?",
                "How does a hash table work?",
                "Explain the difference between BFS and DFS."
            ]
        },
        "dbms": {
            "default": [
                "What is normalization and why is it important?",
                "Explain ACID properties in database transactions.",
                "What is the difference between SQL and NoSQL databases?",
                "What are indexes and how do they improve performance?",
                "Explain different types of joins in SQL."
            ]
        }
    }
    
    subject_questions = questions.get(subject, {"default": ["Practice questions for this subject coming soon!"]})
    topic_questions = subject_questions.get(topic, subject_questions.get("default", []))
    return topic_questions

def find_matching_topic(question: str, knowledge_base: Dict, subject_key: str = "python_programming") -> Tuple[str, str]:
    question_lower = question.lower()
    
    if "general" in knowledge_base:
        for topic, data in knowledge_base["general"].items():
            keywords = data.get("keywords", [])
            for keyword in keywords:
                if keyword.lower() in question_lower:
                    return data.get("answer", ""), "general"
    
    subject_kb = knowledge_base.get(subject_key, {})
    best_match = None
    max_matches = 0
    
    for topic, data in subject_kb.items():
        keywords = data.get("keywords", [])
        match_count = sum(1 for keyword in keywords if keyword.lower() in question_lower)
        if match_count > max_matches:
            max_matches = match_count
            best_match = data
    
    if best_match and max_matches > 0:
        return best_match.get("answer", ""), "subject"
    
    return "", "not_found"

def get_subject_key_from_name(subject_name: str) -> str:
    mapping = {
        "Python Programming": "python_programming",
        "Data Structures": "data_structures",
        "Database Management Systems": "dbms",
        "Operating Systems": "operating_systems",
        "Machine Learning": "machine_learning",
        "Computer Networks": "computer_networks",
        "C Programming": "c_programming",
    }
    return mapping.get(subject_name, "python_programming")

def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "selected_degree" not in st.session_state:
        st.session_state.selected_degree = ""
    if "selected_branch" not in st.session_state:
        st.session_state.selected_branch = ""
    if "selected_year" not in st.session_state:
        st.session_state.selected_year = ""
    if "selected_semester" not in st.session_state:
        st.session_state.selected_semester = ""
    if "selected_language" not in st.session_state:
        st.session_state.selected_language = "english"
    if "show_practice" not in st.session_state:
        st.session_state.show_practice = False

def render_branch_with_tooltip(branch_key: str, branch_data: Dict) -> str:
    abbreviation = branch_data.get("abbreviation", branch_key.upper())
    full_name = branch_data.get("name", branch_key)
    return f'<span class="branch-tooltip">{abbreviation}<span class="tooltip-text">{full_name}</span></span>'

def main():
    initialize_session_state()
    
    courses = load_courses()
    knowledge_base = load_knowledge_base()
    
    st.markdown(DARK_THEME_CSS, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="main-header">
            <h1>🎓 JNTU EduAssist AI</h1>
            <p>Your Multilingual Educational Assistant for JNTU Students</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🌐 Select Your Language")
    language_cols = st.columns(5)
    languages = [
        ("english", "English", True),
        ("telugu", "Telugu", False),
        ("tenglish", "Tenglish", False),
        ("hinglish", "Hinglish", False),
        ("urdu", "Urdu", False)
    ]
    
    for i, (lang_key, lang_name, is_active) in enumerate(languages):
        with language_cols[i]:
            badge_class = "language-active" if is_active else "language-coming"
            status = "" if is_active else " (Coming Soon)"
            st.markdown(f'<span class="language-badge {badge_class}">{lang_name}{status}</span>', unsafe_allow_html=True)
    
    selected_language = st.radio(
        "Choose language:",
        options=["english", "telugu", "tenglish", "hinglish", "urdu"],
        format_func=lambda x: {"english": "English (Active)", "telugu": "Telugu (Coming Soon)", 
                               "tenglish": "Tenglish (Coming Soon)", "hinglish": "Hinglish (Coming Soon)",
                               "urdu": "Urdu (Coming Soon)"}.get(x, x),
        horizontal=True,
        key="language_selector",
        label_visibility="collapsed"
    )
    st.session_state.selected_language = selected_language
    
    if selected_language != "english":
        st.info("🔜 Multilingual responses coming in Phase 2. Currently showing English responses.")
    
    st.markdown("---")
    
    st.markdown("### 📚 Select Your Course")
    col1, col2, col3, col4 = st.columns(4)
    
    degree_options = get_degree_options(courses)
    
    with col1:
        selected_degree = st.selectbox(
            "Degree Type",
            options=[""] + list(degree_options.keys()),
            format_func=lambda x: "Select Degree" if x == "" else degree_options.get(x, x),
            key="degree_select"
        )
        st.session_state.selected_degree = selected_degree
    
    branch_options = get_branch_options(courses, selected_degree) if selected_degree else {}
    
    with col2:
        branch_keys = list(branch_options.keys())
        selected_branch = st.selectbox(
            "Branch",
            options=[""] + branch_keys,
            format_func=lambda x: "Select Branch" if x == "" else f"{branch_options.get(x, {}).get('abbreviation', x)} - {branch_options.get(x, {}).get('name', x)}",
            key="branch_select",
            disabled=not selected_degree
        )
        st.session_state.selected_branch = selected_branch
        
        if selected_branch and selected_branch in branch_options:
            branch_info = branch_options[selected_branch]
            st.caption(f"📌 {branch_info.get('abbreviation', '')} = {branch_info.get('name', '')}")
    
    year_options = get_year_options(courses, selected_degree, selected_branch) if selected_branch else {}
    
    with col3:
        selected_year = st.selectbox(
            "Year",
            options=[""] + list(year_options.keys()),
            format_func=lambda x: "Select Year" if x == "" else year_options.get(x, x),
            key="year_select",
            disabled=not selected_branch
        )
        st.session_state.selected_year = selected_year
    
    semester_options = get_semester_options(courses, selected_degree, selected_branch, selected_year) if selected_year else {}
    
    with col4:
        selected_semester = st.selectbox(
            "Semester",
            options=[""] + list(semester_options.keys()),
            format_func=lambda x: "Select Semester" if x == "" else semester_options.get(x, x),
            key="semester_select",
            disabled=not selected_year
        )
        st.session_state.selected_semester = selected_semester
    
    subjects = get_subjects(courses, selected_degree, selected_branch, selected_year, selected_semester)
    
    if subjects:
        st.markdown("---")
        st.markdown("### 📖 Available Subjects")
        
        subject_cols = st.columns(min(len(subjects), 3))
        
        for idx, (subject_key, subject_data) in enumerate(subjects.items()):
            col_idx = idx % 3
            with subject_cols[col_idx]:
                st.markdown(f"""
                    <div class="subject-card">
                        <h4>{subject_data.get('name', subject_key)}</h4>
                        <p><strong>Code:</strong> {subject_data.get('code', 'N/A')}</p>
                    </div>
                """, unsafe_allow_html=True)
                
                link_col1, link_col2, link_col3 = st.columns(3)
                with link_col1:
                    st.link_button("📋 Syllabus", subject_data.get('syllabus_link', '#'), use_container_width=True)
                with link_col2:
                    st.link_button("📚 Notes", subject_data.get('notes_link', '#'), use_container_width=True)
                with link_col3:
                    st.link_button("📝 Papers", subject_data.get('previous_papers_link', '#'), use_container_width=True)
                
                topics = subject_data.get('topics', [])
                if topics:
                    with st.expander("View Topics"):
                        topic_list = ", ".join([topic.replace("_", " ").title() for topic in topics])
                        st.write(topic_list)
    
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["💬 Ask Questions", "📊 Check Results", "📝 Practice Questions"])
    
    with tab1:
        st.markdown("### Ask Your Question")
        
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if message.get("links"):
                    st.markdown("**📚 Study Materials:**")
                    link_cols = st.columns(3)
                    for i, (label, url) in enumerate(message["links"].items()):
                        with link_cols[i % 3]:
                            st.link_button(label, url, use_container_width=True)
        
        if prompt := st.chat_input("Ask about any topic (e.g., 'Explain loops in Python')"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            with st.chat_message("user"):
                st.markdown(prompt)
            
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    subject_key = "python_programming"
                    current_subject_data = None
                    
                    if subjects:
                        first_subject_key = list(subjects.keys())[0]
                        current_subject_data = subjects[first_subject_key]
                        current_subject_name = current_subject_data.get('name', '')
                        subject_key = get_subject_key_from_name(current_subject_name)
                    
                    answer, match_type = find_matching_topic(prompt, knowledge_base, subject_key)
                    
                    if not answer and subject_key != "python_programming":
                        answer, match_type = find_matching_topic(prompt, knowledge_base, "python_programming")
                    
                    links = {}
                    if current_subject_data:
                        links = {
                            "📋 Syllabus": current_subject_data.get('syllabus_link', '#'),
                            "📚 Notes": current_subject_data.get('notes_link', '#'),
                            "📝 Previous Papers": current_subject_data.get('previous_papers_link', '#')
                        }
                    
                    if answer:
                        st.markdown(answer)
                        
                        if links and match_type == "subject":
                            st.markdown("**📚 Study Materials:**")
                            link_cols = st.columns(3)
                            for i, (label, url) in enumerate(links.items()):
                                with link_cols[i % 3]:
                                    st.link_button(label, url, use_container_width=True)
                        
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "links": links if match_type == "subject" else {}
                        })
                    else:
                        no_match_response = """I couldn't find a specific answer for your question. Here are some suggestions:

1. **Be more specific** - Try asking about specific topics like:
   - "What are variables in Python?"
   - "Explain loops and how they work"
   - "What is object-oriented programming?"

2. **Check your course selection** - Make sure you've selected your Degree, Branch, Year, and Semester above.

3. **Try the Practice Questions tab** - Generate practice questions for your subjects!

Feel free to ask about any topic!"""
                        
                        st.markdown(no_match_response)
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": no_match_response,
                            "links": {}
                        })
    
    with tab2:
        st.markdown("### 📊 JNTUH Results Lookup")
        
        st.markdown("""
            <div class="results-card">
                <h4>🔗 Official JNTUH Results Portals</h4>
                <p>Check your results directly on the official JNTUH websites:</p>
            </div>
        """, unsafe_allow_html=True)
        
        link_col1, link_col2 = st.columns(2)
        with link_col1:
            st.link_button("🌐 JNTUH Results Portal 1", "https://results.jntuh.ac.in/", use_container_width=True)
        with link_col2:
            st.link_button("🌐 JNTUH Results Portal 2", "http://202.63.105.184/results/", use_container_width=True)
        
        st.markdown("---")
        st.markdown("#### 📱 Quick Results Lookup")
        st.markdown("Enter your hall ticket number to fetch results:")
        
        hall_ticket = st.text_input(
            "Hall Ticket Number",
            placeholder="e.g., 21A91A0501",
            max_chars=12,
            key="hall_ticket_input"
        )
        
        if st.button("🔍 Fetch Results", key="fetch_results_btn"):
            if hall_ticket:
                with st.spinner("Fetching results from JNTUH..."):
                    results = fetch_jntuh_results(hall_ticket.strip().upper())
                    
                    if "error" in results:
                        st.error(results["error"])
                    elif results.get("queued"):
                        st.info(results["message"])
                        st.markdown("**Tip:** Click 'Fetch Results' again after a few seconds, or use the official portals above.")
                    elif results.get("success"):
                        data = results.get("data", {})
                        st.success("Results fetched successfully!")
                        
                        if "details" in data:
                            details = data["details"]
                            st.markdown("#### 👤 Student Details")
                            col1, col2 = st.columns(2)
                            with col1:
                                st.write(f"**Name:** {details.get('name', 'N/A')}")
                                st.write(f"**Roll Number:** {details.get('rollNumber', 'N/A')}")
                                st.write(f"**Branch:** {details.get('branch', 'N/A')}")
                            with col2:
                                st.write(f"**Father Name:** {details.get('fatherName', 'N/A')}")
                                st.write(f"**College Code:** {details.get('collegeCode', 'N/A')}")
                        
                        if "results" in data and "semesters" in data["results"]:
                            st.markdown("#### 📝 Semester Results")
                            
                            summary_data = []
                            for semester in data["results"]["semesters"]:
                                sem_name = semester.get("semester", "Unknown")
                                sgpa = semester.get("semesterSGPA", "N/A")
                                credits = semester.get("semesterCredits", 0)
                                backlogs = semester.get("backlogs", 0)
                                summary_data.append({
                                    "Semester": f"Sem {sem_name}",
                                    "SGPA": sgpa,
                                    "Credits": credits,
                                    "Backlogs": int(backlogs) if backlogs else 0
                                })
                            
                            if summary_data:
                                st.markdown("##### 📊 Results Summary")
                                summary_df = pd.DataFrame(summary_data)
                                st.dataframe(summary_df, use_container_width=True, hide_index=True)
                            
                            st.markdown("##### 📚 Detailed Subject-wise Results")
                            for semester in data["results"]["semesters"]:
                                sem_name = semester.get("semester", "Unknown")
                                sgpa = semester.get("semesterSGPA", "N/A")
                                credits = semester.get("semesterCredits", 0)
                                backlogs = semester.get("backlogs", 0)
                                
                                header_text = f"📖 Semester {sem_name} | SGPA: {sgpa} | Credits: {credits}"
                                if backlogs > 0:
                                    header_text += f" | ⚠️ Backlogs: {int(backlogs)}"
                                
                                with st.expander(header_text, expanded=False):
                                    sem_subjects = semester.get("subjects", [])
                                    if sem_subjects:
                                        table_data = []
                                        for subj in sem_subjects:
                                            grade = subj.get('grades', 'N/A')
                                            grade_status = "✅" if grade in ['O', 'A+', 'A', 'B+', 'B', 'C'] else "❌" if grade in ['F', 'Ab'] else "⚪"
                                            table_data.append({
                                                "Subject": subj.get('subjectName', 'Unknown'),
                                                "Code": subj.get('subjectCode', ''),
                                                "Grade": grade,
                                                "Credits": subj.get('credits', 0),
                                                "Status": grade_status
                                            })
                                        
                                        subjects_df = pd.DataFrame(table_data)
                                        st.dataframe(subjects_df, use_container_width=True, hide_index=True)
                    else:
                        st.warning("No results found. Please check your hall ticket number and try again.")
            else:
                st.warning("Please enter a valid hall ticket number.")
    
    with tab3:
        st.markdown("### 📝 Practice Question Generator")
        
        course_subjects = get_subjects(courses, selected_degree, selected_branch, selected_year, selected_semester)
        
        if course_subjects and isinstance(course_subjects, dict) and len(course_subjects) > 0:
            subject_names = {key: data.get('name', key) for key, data in course_subjects.items()}
            selected_subject = st.selectbox(
                "Select Subject",
                options=list(subject_names.keys()),
                format_func=lambda x: subject_names.get(x, x),
                key="practice_subject"
            )
            
            subject_data = course_subjects.get(selected_subject, {})
            topics = subject_data.get('topics', ['default'])
            
            selected_topic = st.selectbox(
                "Select Topic (Optional)",
                options=['default'] + topics,
                format_func=lambda x: "All Topics" if x == 'default' else x.replace('_', ' ').title(),
                key="practice_topic"
            )
            
            if st.button("🎯 Generate Practice Questions", key="generate_practice"):
                st.session_state.show_practice = True
            
            if st.session_state.show_practice:
                questions = generate_practice_questions(selected_subject, selected_topic)
                st.markdown("#### 📋 Practice Questions:")
                for i, q in enumerate(questions, 1):
                    st.markdown(f"""
                        <div class="subject-card">
                            <p><strong>Q{i}:</strong> {q}</p>
                        </div>
                    """, unsafe_allow_html=True)
                
                st.info("💡 Tip: Try answering these questions, then use the Ask Questions tab to verify your answers!")
        else:
            st.info("Please select your course details above to generate practice questions.")
    
    with st.sidebar:
        st.markdown("## 🎓 JNTU EduAssist")
        st.markdown("---")
        
        st.markdown("### 📌 Quick Info")
        if selected_degree:
            st.success(f"**Degree:** {degree_options.get(selected_degree, '')}")
        if selected_branch and selected_branch in branch_options:
            branch_info = branch_options[selected_branch]
            st.info(f"**Branch:** {branch_info.get('abbreviation', '')} ({branch_info.get('name', '')})")
        if selected_year:
            st.write(f"**Year:** {year_options.get(selected_year, '')}")
        if selected_semester:
            st.write(f"**Semester:** {semester_options.get(selected_semester, '')}")
        
        st.markdown("---")
        st.markdown("### 💡 Tips")
        st.markdown("""
        - Select your course details first
        - Use the Results tab to check grades
        - Generate practice questions
        - Ask questions in chat
        """)
        
        st.markdown("---")
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        **JNTU EduAssist AI** helps JNTUH students with:
        - Course materials & syllabi
        - Academic results lookup
        - Practice question generation
        - Q&A assistance
        
        **Supported Degrees:**
        B.Tech, M.Tech, MBA, MCA, B.Pharmacy, M.Pharmacy, Pharm.D
        """)

if __name__ == "__main__":
    main()
