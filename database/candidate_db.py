from database.db import get_connection

def add_candidate(name, email, phone, resume_path, skills):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO candidates
    (name, email, phone, resume_path, extracted_skills)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            name,
            email,
            phone,
            resume_path,
            ", ".join(skills)
        )
    )

    conn.commit()

    cursor.close()
    conn.close()