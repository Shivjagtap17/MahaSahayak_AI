
from sqlalchemy import text

from backend.app.database import engine


def check_database_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            value = result.scalar_one()

            print("Database connection successful!")
            print("Query result:", value)

    except Exception as error:
        print("Database connection failed.")
        print("Error type:", type(error).__name__)
        raise


if __name__ == "__main__":
    check_database_connection()

