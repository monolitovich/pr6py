from sqlalchemy import func, select

from databaseEngine import DatabaseEngine
from models import Author, Book, init_db


if __name__ == "__main__":
    db_engine = DatabaseEngine()

    print(f"Движок {db_engine.get_engine()} успешно создан.")

    init_db(db_engine.get_engine())

    with db_engine.get_session() as session:
        author1 = Author(name = "Толстой", birth_year = 1828)
        author2 = Author(name = "Достоевский", birth_year = 1821)
        author3 = Author(name = "Пушкин", birth_year = 1799)

        book1 = Book(title = "Война и мир", year = 1869, author = author1)
        book2 = Book(title = "Преступление и наказание", year = 1866, author = author2)
        book3 = Book(title = "Евгений Онегин", year = 1833, author = author3)
        book4 = Book(title = "Анна Каренина", year = 1877, author = author1)
        book5 = Book(title = "Идиот", year = 1869, author = author2)

        session.add_all([author1, author2, author3, book1, book2, book3, book4, book5])
        session.commit()


    with db_engine.get_session() as session:

        stmt = select(Author)
        std = session.scalars(stmt).all()

        for auth in std:
            print(f"Имя автора: {auth.name}")

            if auth.name == "Толстой":
                auth.name = "Лев Толстой"

        session.commit()

    with db_engine.get_session() as session:
        books_all = select(Book)
        books = session.scalars(books_all).all()

        for book in books:
            if book.title == "Идиот":
                session.delete(book)

        session.commit()

    with db_engine.get_session() as session:
        stmt = select(Book).order_by(Book.year.desc())
        books_desc = session.scalars(stmt).all()
    
        for book in books_desc:
            print(f"{book.title} ({book.year})")

    with db_engine.get_session() as session:
        stmt = select(Book).where(Book.year > 1950)
        modern_books = session.scalars(stmt).all()

        if not modern_books:
            print("Таких книг в базе нет")
        for book in modern_books:
            print(f"- {book.title} ({book.year})")

    with db_engine.get_session() as session:
        target_name = "Лев Толстой"

        stmt = select(Author).where(Author.name == target_name)
        author = session.scalars(stmt).first()
        if author:
            print(f"Найдено: {author.name}, родился в {author.birth_year} году.")
        else:
            print("Автор не найден")

    with db_engine.get_session() as session:
        stmt = select(func.count(Book.id))
        total_books = session.scalar(stmt)

        print(f"Общее количество книг в базе данных: {total_books}")

    with db_engine.get_session() as session:
        stmt = select(Book).order_by(Book.title.asc()).limit(3)
        top_books = session.scalars(stmt).all()

        for book in top_books:
            print(f"- {book.title}")




