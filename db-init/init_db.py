from sqlalchemy import create_engine, Column, Integer, text
from sqlalchemy.orm import declarative_base
import time
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://myuser:mypassword@postgres:5432/mydb"
)

Base = declarative_base()

class Counter(Base):
    __tablename__ = "counter"
    id = Column(Integer, primary_key=True)
    value = Column(Integer, nullable=False)

def main():
    # Wait for Postgres
    for _ in range(10):
        try:
            engine = create_engine(DATABASE_URL)
            engine.connect()
            break
        except Exception:
            print("⏳ Waiting for Postgres...")
            time.sleep(2)

    engine = create_engine(DATABASE_URL)

    # Create tables
    Base.metadata.create_all(engine)

    # Insert initial row if missing
    with engine.begin() as conn:
        count = conn.execute(
            text("SELECT COUNT(*) FROM counter")
        ).scalar()

        if count == 0:
            conn.execute(
                text("INSERT INTO counter (value) VALUES (0)")
            )
            print("✅ Inserted initial counter row")

    print("✅ Database initialization complete")

if __name__ == "__main__":
    main()
