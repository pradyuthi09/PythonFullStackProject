# 🚀CareerFit

CareerFit is a web application designed to help job seekers evaluate their eligibility for specific job roles and discover suitable career opportunities. Users can upload their resumes in PDF or DOCX format and select a desired job role or let the system suggest roles based on their skills.

The system automatically extracts skills from the uploaded resume and compares them with the skills required for the selected role or all available roles in the database. Based on this comparison, CareerFit provides:

## KeyFetures
_ **Found Skills**: Skills detected in the resume.

_ **Missing Skills**: Skills required for the role but not present in the resume.

_ **Eligibility Status**: Whether the candidate meets all required skills for a specific role.

_ **Job Suggestions**: Lists other roles where the candidate has a high skill match (e.g., 70% or more), along with missing skills and match percentages.


All uploaded resumes, analysis results, and suggested roles are stored in a database, allowing users to track their skill gaps, eligibility, and career options over time.

## Project Structure

CARRERFIT/
|
|---src/                #core application logic
|    |---logic.py       #Busiess logic and task
operations
|     |__db.py          #Database operations
|
|---api/                #Backend API
|    |__main.py         #FastAPI endpoints
|
|----frontend/          #Frontend application
|    |__app.py          #streamlit web interface
|
|____requirements.txt   #python Dependencies
|
|____README.md          #project documentation
|
|
|____.env               #python Variables



## Quick Start

### prerequisities

-Python 3.8 or higher
-A Supabase account
-Git(Push,cloning)

### 1.Clone or Download the Project

# Option 1: Clone with Git
git clone  <repository-url>

# option 2:Download the extract the Zip file

### 2.Install Dependencies

# Install all requires Python packages
pip install -r requirements.txt

### 3.Set Up Supabase Database

1.Create a Supabase Project:

2.Create the Tasks Table:

-Go to the SQL Editor in your Supabase dashboard
-Run this SQL command:

```sql
##  1. users table (custom app info) 
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY REFERENCES auth.users(id),  -- link to Supabase Auth
    name TEXT NOT NULL,
    role TEXT DEFAULT 'candidate',                  -- admin/candidate
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

## 3.roles table 
CREATE TABLE IF NOT EXISTS roles (
    id SERIAL PRIMARY KEY,
    role_name TEXT UNIQUE NOT NULL,
    required_skills TEXT NOT NULL,
    job_description TEXT,
    role_responsibilities TEXT
);

## 4.skills table 
CREATE TABLE IF NOT EXISTS skills (
    id SERIAL PRIMARY KEY,
    skill TEXT UNIQUE NOT NULL
);

## 5.  resumes table 
CREATE TABLE IF NOT EXISTS resumes (
    id SERIAL PRIMARY KEY,
    user_id UUID REFERENCES users(id),             -- link to custom users table
    filename TEXT NOT NULL,
    filepath TEXT NOT NULL,
    found_skills TEXT,
    missing_skills TEXT,
    role_id INTEGER REFERENCES roles(id),
    eligible TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

## 6.job_suggestions --------------------
CREATE TABLE IF NOT EXISTS job_suggestions (
    id SERIAL PRIMARY KEY,
    resume_id INTEGER REFERENCES resumes(id),
    role_id INTEGER REFERENCES roles(id),
    match_percentage NUMERIC,
    suggested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

## 7.audit_logs
CREATE TABLE IF NOT EXISTS audit_logs (
    id SERIAL PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    action TEXT,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


```
3. **Get Your Credentials:

### 4.Configure Environment Variables

1. Create a  `.env` file in the projecr root

2.Add your Supabase credentials to `.env`:
SUPABASE_URL=your_project_url_here
SUPABASE_KEY=your_anon_key_here
 
### 5.Run the Application

## Streamlit Frontend
streamlit run frontend/app.py

The app will open in your browser at `http://localhost:8000`

## How to use

## Technical Details

### Technilogies Used

_ **Frontend**:  Streamlit (file uploader, dropdowns, tables)

_**Backend**: FastAPI (Python) – handles resume upload, skill extraction, eligibility check, job suggestions

_**Database**: Supabase (PostgreSQL) + Supabase Storage for uploaded resumes


_**Python Libraries**: pdfplumber, python-docx, supabase, pandas (optional), python-dotenv, python-multipart, streamlit (if using Streamlit frontend)

### Key Components

1. **src/db.py**:Database operations 
    -Handles all CRUD operations with Supabse

2.**src/logic.py**:Business logic 
    -Task validation and processing

## Troubleshooting

## Common Issues

  ## write errors here and solutions


## Future enhancements

Ideas for enhnacing this project:

_ **AI-Powered Skill Extraction**:Use NLP to intelligently detect skills, certifications, and soft skills from resumes.

_**Resume Scoring & Ranking**:Automatically score and rank resumes based on skill match and experience.

_**Job Suggestions & Career Path**:Recommend alternative roles and skill-gap improvements; link to courses or certifications

_**PDF/Report Generation**:Generate downloadable reports showing skills, eligibility, and suggested jobs.

_**Smart Analytics & Visualization**:Display skill gaps, match percentages, and trends with charts and dashboards.


## Support

If you encounter any issues or have questions:
Email id:pradyuthigovardana09@gmail.com
Mobile No:XXXXXXXXXX
