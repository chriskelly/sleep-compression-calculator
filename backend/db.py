from sqlmodel import Session, create_engine

# SQLite URL for blog database (file will be created in the backend folder)
DATABASE_URL = "sqlite:///./data.db"
# Create engine with thread check disabled for SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)


# Dependency to get a DB session
def get_session():
    with Session(engine) as session:
        yield session
