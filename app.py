import streamlit as st
from database import engine, SessionLocal, Base
from models import Produto
from auth import autenticar, criar_usuario

Base.metadata.create_all(bind=engine)

st.set_page_config(layout="wide")

# ================= LOGIN =================

if "logado" not in st.session_state:
    st.session_state.logado = False

if not st.session_state.logado:
    st.title("🔐 Login")

    user = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if autenticar(user, senha):
            st.session_state.logado = True
            st.success("Login realizado!")
        else:
            st.error("Credenciais inválidas")

    if st.button("Criar conta"):
        criar_usuario(user, senha)
        st.success("Usuário criado!")

    st.stop()

# ================= APP =================

st.title("📦 Sistema Profissional de Estoque")

db = SessionLocal()

st.subheader("➕ Novo Produto")

nome = st.text_input("Produto")
estoque = st.number_input("Estoque", 0)
minimo = st.number_input("Mínimo", 0)
consumo = st.number_input("Consumo Médio", 1)
fornecedor = st.text_input("Fornecedor")

if st.button("Salvar Produto"):
    produto = Produto(
        nome=nome,
        estoque=estoque,
        minimo=minimo,
        consumo_medio=consumo,
        fornecedor=fornecedor
    )
    db.add(produto)
    db.commit()
    st.success("Produto salvo!")

# ================= LISTA =================

st.subheader("📊 Estoque")

produtos = db.query(Produto).all()

dados = []
for p in produtos:
    giro = p.consumo_medio / (p.estoque if p.estoque > 0 else 1)

    dados.append({
        "Produto": p.nome,
        "Estoque": p.estoque,
        "Mínimo": p.minimo,
        "Giro": round(giro, 2),
        "Fornecedor": p.fornecedor
    })

st.dataframe(dados)

# ================= ALERTA =================

st.subheader("⚠️ Alerta")

alerta = [p for p in produtos if p.estoque <= p.minimo]

if alerta:
    st.error("Produtos com estoque baixo!")

    for p in alerta:
        st.write(f"{p.nome} precisa de reposição")

else:
    st.success("Tudo certo!")
