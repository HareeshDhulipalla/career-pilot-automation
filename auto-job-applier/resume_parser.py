from pdfminer.high_level import extract_text

def parse_resume(file_path):
    text = extract_text(file_path)

    # Define a custom set of skills
    skill_keywords = [
        "Python", "Machine Learning", "Deep Learning", "HTML", "CSS",
        "Flask", "FastAPI", "Langchain", "AWS", "MySQL", "MongoDB",
        "GitHub", "VS Code", "Google Colab", "Postman"
    ]

    # Extract matching skills
    found_skills = [skill for skill in skill_keywords if skill.lower() in text.lower()]

    return {
        "text": text,
        "skills": found_skills
    }
