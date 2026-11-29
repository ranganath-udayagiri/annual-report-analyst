from sqlalchemy import select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

from database import engine


class Base(DeclarativeBase):
    pass


class CompanyDB(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    sector: Mapped[str]


if __name__ == "__main__":
    with Session(engine) as session:
        companies = session.scalars(select(CompanyDB).order_by(CompanyDB.id))
        for c in companies:
            print(c.id, c.name, c.sector)