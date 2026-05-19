from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy import event


engine = create_engine(
    "sqlite:///./notes.db",
    connect_args={"check_same_thread": False},
)


@event.listens_for(engine, "connect")
def set_qslite_pragma(db_connection, connection_record):
    cursor = db_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
