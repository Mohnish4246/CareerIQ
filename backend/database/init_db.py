
from backend.database.database import Base, engine

# Import existing models so SQLAlchemy registers their tables.
from backend.models import Student, User

# Import the new model so its table is registered too.
from backend.models.roadmap_progress import RoadmapProgress


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
