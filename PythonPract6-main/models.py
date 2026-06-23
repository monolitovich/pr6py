from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from typing import List

class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = 'Author'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    birth_year: Mapped[int] = mapped_column()

    books: Mapped[List["Book"]] = relationship(back_populates="author")

class Book(Base):
    __tablename__ = 'Books'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    year: Mapped[int] = mapped_column()

    author_id: Mapped[int] = mapped_column(ForeignKey('Author.id'))

    author: Mapped["Author"] = relationship(back_populates="books")

def init_db(engine):
    Base.metadata.create_all(engine)
