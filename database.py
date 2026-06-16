#importar bibliotecas
from flask_login import UserMixin
from sqlalchemy import create_engine, String, Integer, Column, DateTime, ForeignKey, Float
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.security import generate_password_hash, check_password_hash

#base de dados
engine = create_engine('mysql+pymysql://root:senaisp@localhost:3306/web_flashlog')

#todos
db_session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()
Base.query = db_session.query_property()

class Funcionario(Base, UserMixin):
    __tablename__ = 'funcionario'
    id= Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    senha = Column(String, nullable=False)
    cpf = Column(String, nullable=False, unique=True)
    data_nascimento = Column(DateTime, nullable=False)
    email = Column(String, nullable=False, unique=True)

    def __repr__(self):
        return f'<Funcionario {self.nome}>'