import bcrypt
from models import Usuario
from database import SessionLocal

def criar_usuario(username, senha):
    db = SessionLocal()
    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())

    user = Usuario(username=username, senha=senha_hash.decode())
    db.add(user)
    db.commit()

def autenticar(username, senha):
    db = SessionLocal()
    user = db.query(Usuario).filter_by(username=username).first()

    if user and bcrypt.checkpw(senha.encode(), user.senha.encode()):
        return True
    return False
