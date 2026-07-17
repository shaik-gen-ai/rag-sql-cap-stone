from sql.db import SessionLocal
from sqlalchemy import text


def get_user_by_email(email):

    session = SessionLocal()

    query = text(
        """
        SELECT *
        FROM users
        WHERE email = :email
        """
    )

    result = session.execute(
        query,
        {
            "email": email
        }
    ).fetchone()

    session.close()

    return result