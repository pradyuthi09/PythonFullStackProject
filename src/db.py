import os
from supabase import create_client, Client

# -------------------- Supabase Client Initialization --------------------
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# -------------------- Table: users --------------------
# """Insert a new user linked to Supabase Auth ID"""
def create_user(user_id, name, role="candidate"):
    data = {"id": user_id, "name": name, "role": role}
    return supabase.table("users").insert(data).execute()

# """Fetch a user by their ID"""
def get_user_by_id(user_id):
    result = supabase.table("users").select("*").eq("id", user_id).execute()
    return result.data[0] if result.data else None

# """Fetch all users with a specific role"""
def get_users_by_role(role):
    return supabase.table("users").select("*").eq("role", role).execute().data

#  """Update user info"""
def update_user(user_id, name=None, role=None):
    updates = {}
    if name: updates["name"] = name
    if role: updates["role"] = role
    if not updates: return None
    return supabase.table("users").update(updates).eq("id", user_id).execute()

# """Delete user (optional, generally handle via Supabase Auth)"""
def delete_user(user_id):
    return supabase.table("users").delete().eq("id", user_id).execute()

# -------------------- Table: roles --------------------


def create_role(role_name, required_skills, job_description=None, role_responsibilities=None):
    data = {
        "role_name": role_name,
        "required_skills": required_skills,
        "job_description": job_description,
        "role_responsibilities": role_responsibilities
    }
    return supabase.table("roles").insert(data).execute()

def list_roles():
    return supabase.table("roles").select("*").execute().data

def get_role(role_id):
    result = supabase.table("roles").select("*").eq("id", role_id).execute()
    return result.data[0] if result.data else None

def update_role(role_id, role_name=None, required_skills=None, job_description=None, role_responsibilities=None):
    updates = {}
    if role_name: updates["role_name"] = role_name
    if required_skills: updates["required_skills"] = required_skills
    if job_description: updates["job_description"] = job_description
    if role_responsibilities: updates["role_responsibilities"] = role_responsibilities
    if not updates: return None
    return supabase.table("roles").update(updates).eq("id", role_id).execute()

def delete_role(role_id):
    return supabase.table("roles").delete().eq("id", role_id).execute()

# -------------------- Table: skills --------------------
def add_skill(skill):
    return supabase.table("skills").insert({"skill": skill}).execute()

def list_skills():
    return supabase.table("skills").select("*").execute().data

def get_skill(skill_id):
    result = supabase.table("skills").select("*").eq("id", skill_id).execute()
    return result.data[0] if result.data else None

def update_skill(skill_id, skill):
    return supabase.table("skills").update({"skill": skill}).eq("id", skill_id).execute()

def delete_skill(skill_id):
    return supabase.table("skills").delete().eq("id", skill_id).execute()

# -------------------- Table: resumes --------------------
def insert_resume(user_id, filename, filepath, found_skills, missing_skills, role_id, eligible):
    data = {
        "user_id": user_id,
        "filename": filename,
        "filepath": filepath,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "role_id": role_id,
        "eligible": eligible
    }
    return supabase.table("resumes").insert(data).execute()

def list_resumes_by_user(user_id):
    return supabase.table("resumes").select("*").eq("user_id", user_id).execute().data

def get_resume(resume_id):
    result = supabase.table("resumes").select("*").eq("id", resume_id).execute()
    return result.data[0] if result.data else None

def update_resume(resume_id, **kwargs):
    if not kwargs: return None
    return supabase.table("resumes").update(kwargs).eq("id", resume_id).execute()

def delete_resume(resume_id):
    return supabase.table("resumes").delete().eq("id", resume_id).execute()

# -------------------- Table: job_suggestions --------------------
def insert_suggestion(resume_id, role_id, match_percentage):
    data = {"resume_id": resume_id, "role_id": role_id, "match_percentage": match_percentage}
    return supabase.table("job_suggestions").insert(data).execute()

def list_suggestions_for_resume(resume_id):
    return supabase.table("job_suggestions").select("*").eq("resume_id", resume_id).execute().data

def delete_suggestion(suggestion_id):
    return supabase.table("job_suggestions").delete().eq("id", suggestion_id).execute()

# -------------------- Table: audit_logs (optional) --------------------
def log_action(user_id, action, details):
    data = {"user_id": user_id, "action": action, "details": details}
    return supabase.table("audit_logs").insert(data).execute()
