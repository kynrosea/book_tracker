from enum import Enum
import datetime
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String, DateTime, Text
from sqlalchemy import UniqueConstraint
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

class Genre(str, Enum):
    FANTASY = 'fantasy'
    DRAMA = 'drama'
    ROMANCE = 'romance'
    MYSTERY = 'mystery'
    SELF_HELP = 'self-help'
    HISTORY = 'history'
    YOUNG_ADULT = 'young adult'
    NONFICTION = 'nonfiction'
    SPORTS = 'sports'
    DARK_ROMANCE = 'dark romance'

class Status(str, Enum):
    READING = 'currently reading'
    READ = 'read'
    TBR = 'to be read'

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user_account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(30), nullable=False)
    birth_date: Mapped[datetime.datetime] = mapped_column(DateTime(), nullable=False)
    created_date: Mapped[datetime.datetime] = mapped_column(DateTime(), default=datetime.datetime.now, nullable=False)

class Book(Base):
    __tablename__ = "book"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    genre_one: Mapped[Genre] = mapped_column(nullable=False)
    genre_two: Mapped[Optional[Genre]]
    genre_three: Mapped[Optional[Genre]]
    cover_image: Mapped[Optional[str]] = mapped_column(String(300))
    description: Mapped[Optional[str]] = mapped_column(Text)

class UserBook(Base):
    __tablename__ = "user_books"
    __table_args__ = (UniqueConstraint("user_id", "book_id", name="unique_user_book"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_account.id", ondelete="CASCADE"), nullable=False)
    book_id: Mapped[int] = mapped_column(ForeignKey("book.id", ondelete="CASCADE"), nullable=False)
    reading_status: Mapped[Status] = mapped_column(nullable=False)
    rating: Mapped[Optional[int]]

    user = relationship("User")
    book = relationship("Book")
