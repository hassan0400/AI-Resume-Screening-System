SKILL_SET = [
    "python",
    "machine learning",
    "artificial neural networks",
    "computer vision",
    "natural language processing",
    "react",
    "next.js",
    "git",
    "github",
    "api integration",
    "data analysis",
    "mongodb",
    "mysql",
    "jwt",
    "redis",
    "php",
    "java",
    "sql"
]

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILL_SET:

        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))