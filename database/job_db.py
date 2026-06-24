from database.db import get_connection

def add_job(title, description, required_skills):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO job_descriptions
    (title, description, required_skills)
    VALUES (%s, %s, %s)
    """

    cursor.execute(
        query,
        (
            title,
            description,
            required_skills
        )
    )

    conn.commit()

    cursor.close()
    conn.close()