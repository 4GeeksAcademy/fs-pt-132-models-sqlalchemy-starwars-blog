from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
db = SQLAlchemy()

#user - profile - posts - isntruments


#siempre debe de ir antes de las tablas que asocia 
class UserInstruments(db.Model):
    __tablename__ = "user_instrument"
    id: Mapped[int] = mapped_column(primary_key=True)
    #N-N
    #conexion a traves de foreingKey
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    instrument_id: Mapped[int] = mapped_column(ForeignKey('instrument.id'), nullable=False)
    #nos traemos informacion y ponemos informacion
    user: Mapped['User'] = relationship(back_populates="instrument_association")
    instrument: Mapped['Instrument'] = relationship(back_populates="user_association")
    level: Mapped[int] = mapped_column(nullable=False)


class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    #1-1
    profile: Mapped['Profile'] = relationship(back_populates="user")
    #1-N
    posts: Mapped[List['Posts']] = relationship(back_populates="author")
    #N-N
    instrument_association: Mapped[List["UserInstruments"]] = relationship(back_populates="user")


    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
            #"profile": self.profile.serialize() if self.profile else None
        }

class Profile(db.Model):
    __tablename__ = "profile"
    id: Mapped[int] = mapped_column(primary_key=True)
    bio: Mapped[str] = mapped_column(Text)
    #relacion 1-1
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), unique=True)
    user: Mapped['User'] = relationship(back_populates="profile")
    
    def serialize(self):
        return {
            "id": self.id,
            "bio": self.bio,
        }

class Posts(db.Model):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    #relacion 1-N
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    author: Mapped['User'] = relationship(back_populates="posts")


class Instrument(db.Model):
    __tablename__ = "instrument"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(25), nullable=False, unique=True)
    #N-N
    user_association: Mapped[List["UserInstruments"]] = relationship(back_populates="instrument")

