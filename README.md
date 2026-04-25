# Sistema de Estoque

Sistema profissional de controle de estoque desenvolvido em Python com Streamlit.

## 🚀 Funcionalidades

- 🔐 Autenticação de usuários com cadastro e login
- 📦 Gerenciamento de produtos
- ⚠️ Alertas de estoque baixo
- 📊 Visualização de dados com giro de estoque
- 💾 Banco de dados SQLite

## 🛠️ Tecnologias

- Python 3.13+
- Streamlit
- SQLAlchemy
- bcrypt
- SQLite

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/Brendosantos3625/estoque_py.git
cd estoque_py
```

2. Instale as dependências:
```bash
pip install streamlit sqlalchemy bcrypt
```

## ▶️ Execução

```bash
streamlit run app.py
```

Acesse http://localhost:8501 no navegador.

## 📁 Estrutura

```
estoque_py/
├── app.py          # Aplicação principal
├── database.py     # Configuração do banco
├── models.py       # Models SQLAlchemy
├── auth.py         # Autenticação
├── estoque.db      # Banco de dados (criado automaticamente)
└── README.md       # Documentação
```
