from nlp.skill_matcher import skill_match

candidate_skills = [
    "python",
    "machine learning",
    "artificial neural networks",
    "computer vision",
    "natural language processing",
    "react",
    "git",
    "github",
    "mongodb",
    "mysql",
    "sql"
]

required_skills = [
    "python",
    "machine learning",
    "natural language processing",
    "sql",
    "git"
]

score, matched = skill_match(
    candidate_skills,
    required_skills
)

print("Score:", score)
print("Matched Skills:", matched)