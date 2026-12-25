from sqlalchemy import Integer, String, create_engine
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column
)

class Base(DeclarativeBase):
    pass

class Drone(Base):
    __tablename__ = "drones"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    battery: Mapped[int] = mapped_column(Integer)
    mission: Mapped[str] = mapped_column(String)

engine = create_engine("sqlite:///drones.db")