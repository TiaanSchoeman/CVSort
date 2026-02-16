import re
from app.models.candidates import Candidate

def extract_email(text:str): 
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group(0) if match else None

def extract_name(text:str):
    lines = text.strip().splitlines()
    return lines[0] if lines else None

def extract_skills(text:str):
    skills = [ "Python", "Java", "C++", "JavaScript", "SQL", "AWS", "Docker", "Kubernetes",]
    found_skills = [s for s in skills if s.lower() in text.lower()]
    return found_skills

def extract_years(text:str):
    match = re.search(r"(\d+)\s+years?", text.lower())
    return int(match.group(1)) if match else None

def parse_text(text: str) -> Candidate:
    return Candidate(
        name=extract_name(text),
        email=extract_email(text),
        skills=extract_skills(text),
        years_experience=extract_years(text),
        score=0.0,
    )