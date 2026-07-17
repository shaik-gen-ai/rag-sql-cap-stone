from sql.db import engine

from sql.models import Base

if __name__ == "__main__":

    Base.metadata.create_all(bind=engine)

    print(
        "All tables created successfully"
    )