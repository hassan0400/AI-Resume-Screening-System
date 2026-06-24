def skill_match(candidate_skills, required_skills):

    candidate_set = set(
        [s.strip().lower() for s in candidate_skills]
    )

    required_set = set(
        [s.strip().lower() for s in required_skills]
    )

    matched = candidate_set.intersection(
        required_set
    )

    score = (
        len(matched) /
        len(required_set)
    ) * 100

    return round(score, 2), list(matched)