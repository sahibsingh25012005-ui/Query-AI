# QueryAI – Natural Language to SQL

An end-to-end application that converts natural language questions into SQL queries using Gemini LLM and retrieves data from a MySQL database.

## Overview

QueryAI allows users to interact with a MySQL database using simple English questions instead of writing SQL queries manually.

The application uses Google's Gemini LLM to generate SQL queries, executes them against a connected MySQL database, and displays the retrieved results as a Pandas DataFrame.

## How It Works

1. **User Input:** The user enters a question in natural language through the Streamlit interface.
2. **SQL Generation:** Gemini LLM converts the question into a MySQL query.
3. **Database Connection:** SQLAlchemy and PyMySQL connect the application to the MySQL database.
4. **Query Execution:** The generated SQL query is executed against the database.
5. **Result Display:** The retrieved data is returned and displayed as a Pandas DataFrame.

## Tech Stack

- **Python** – Application development
- **Streamlit** – User interface
- **Gemini LLM** – Natural language to SQL generation
- **MySQL** – Database management
- **SQLAlchemy** – Database connection and query execution
- **PyMySQL** – MySQL database driver
- **Pandas** – Data retrieval and tabular result display

## Project Structure

```text
QueryAI/
│
├── app.py
├── llm.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── screenshots/
```

| File | Description |
|---|---|
| `app.py` | Streamlit application interface and workflow |
| `llm.py` | Gemini LLM integration and SQL generation |
| `database.py` | MySQL database connection and query execution |
| `requirements.txt` | Required Python libraries |
| `.env.example` | Environment variable template |
| `.gitignore` | Files excluded from GitHub |

## Database Schema

The application is configured to work with a MySQL database named `student`.

The database includes the following tables:

**1. students**
- student_id
- first_name
- last_name
- gender
- city
- department_id

**2. departments**
- department_id
- department_name
- department_head
- total_faculty
- building

**3. results**
- result_id
- student_id
- student_name
- total_marks
- verdict

**Table Relationships:**
- `students.department_id = departments.department_id`
- `students.student_id = results.student_id`

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sahibsingh25012005-ui/Query-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd Query-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Configure your MySQL database connection in `database.py` using your own database credentials.

### 6. Configure MySQL

- Install and start MySQL.
- Create the `student` database.
- Create the required tables.
- Add your database records.
- Ensure the database connection settings match your local MySQL setup.

### 7. Run the Application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Key Features

- Natural language input for database queries.
- SQL query generation using Gemini LLM.
- MySQL database integration.
- Automated SQL query execution.
- Results displayed in a Pandas DataFrame.
- Basic SELECT-only query validation.

## Project Demo

Add your application screenshots here:

```markdown
!
## Project Screenshots

### 1. Application Interface

![Application Interface](Screenshots/Application%20Inteface%20with%20Question.png)

### 2. Generated SQL Query and Returned DataFrame

![Generated SQL Query and Returned DataFrame](Screenshots/Generated%20Query%20and%20Returned%20Dataframe.png)


```

## Future Improvements

- Improve SQL query validation and security.
- Add support for more database schemas.
- Improve query generation accuracy.
- Add voice-based natural language input.

## Author

**Sahib Singh**

GitHub: https://github.com/sahibsingh25012005-ui

LinkedIn: https://linkedin.com/in/sahibsingh45
