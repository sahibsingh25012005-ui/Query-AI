import streamlit as st

from llm import generate_sql
from database import execute_query

st.set_page_config(
    page_title="QueryAI | Text to SQL",
    page_icon="⚡",
    layout="wide"
)
# Initialize query cache
if "query_cache" not in st.session_state:
    st.session_state.query_cache = {}

prompt = ["""
    You are an expert MySQL developer.
    Database schema:

    Table: students
    Columns:
    student_id, first_name, last_name,
    gender, city, department_id

    Table: departments
    Columns:
    department_id, department_name,
    department_head, total_faculty, building

    Table: results
    Columns:
    result_id, student_id, student_name,
    total_marks, verdict

    Relationships:
    students.department_id = departments.department_id
    students.student_id = results.student_id
    
    Rules:
    1:Do not add (```sql) in front and (```) in end of the query.
    2:Give query teminated with (;).
    Examples:
    1.Example question: "How many students?"
    Example SQL: "SELECT COUNT(*) FROM students;"
    2.Example question: "List all students in the Computer Science department."
    Example SQL: "SELECT * FROM students WHERE department_id = (SELECT department_id FROM departments WHERE department_name = 'Computer Science');"


    """]


@st.cache_data(ttl=86400)
def get_cached_sql(question, prompt):
    return generate_sql(question, prompt)


st.markdown("""
<style>

.stApp {
    background: #10141c;
    color: #f1f5f9;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header {
    visibility: hidden;
}

.main-title {
    font-size: 34px;
    font-weight: 750;
    color: #f8fafc;
    margin-bottom: 5px;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 30px;
}

.section-title {
    font-size: 21px;
    font-weight: 650;
    color: #e2e8f0;
    margin-top: 25px;
    margin-bottom: 12px;
}

div[data-testid="stTextArea"] textarea {
    background: #1e293b;
    color: white;
    border: 1px solid #334155;
    border-radius: 10px;
    font-size: 16px;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #6366f1;
    box-shadow: 0 0 0 1px #6366f1;
}

.stButton > button {
    background: #6366f1;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 25px;
    font-weight: 600;
    height: 45px;
}

.stButton > button:hover {
    background: #4f46e5;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: #1e293b;
    padding: 18px;
    border: 1px solid #334155;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

div[data-testid="stMetricValue"] {
    color: #f8fafc;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

div[data-testid="stCode"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 55px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="main-title">⚡ QueryAI</div>
<div class="subtitle">
    AI-powered database assistant · Convert natural language into SQL
</div>
""", unsafe_allow_html=True)


question = st.text_input(
    "Ask anything about your student database"
)

if st.button("Generate & Execute"):

    if question:

        try:
            cache_key = " ".join(question.lower().split())

            if cache_key in st.session_state.query_cache:
                st.info("⚡ Cached result found! Skipping Gemini and MySQL.")

                cached_data = st.session_state.query_cache[cache_key]

                sql = cached_data["sql"]
                df = cached_data["df"]
            else:
               with st.spinner("Generating SQL..."):
                sql = get_cached_sql(question.strip(), prompt)

                # Basic safety validation
                cleaned_sql = sql.strip().rstrip(";")
                st.subheader("Generated SQL Query")
                st.code(cleaned_sql, language="sql")
                #st.code(cleaned_sql, language="sql")

                with st.spinner("Fetching data..."):

                    df = execute_query(cleaned_sql)

                st.subheader("Query Results")
                st.dataframe(df, use_container_width=True)

                st.success(f"Found {len(df)} records.")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")

