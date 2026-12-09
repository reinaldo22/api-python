# api-python

Backend Python com FastAPI e PostgreSQL — CRUD de usuários.

## Como rodar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz com a conexão do banco:

```
DATABASE_URL=postgresql+psycopg2://usuario:senha@localhost:5432/api_python
```

Crie as tabelas com o Alembic (a primeira migration já vem no projeto):

```bash
alembic upgrade head
```

Suba a API:

```bash
uvicorn app.main:app --reload
```

Documentação automática: http://127.0.0.1:8000/docs

## Como rodar com Docker

```bash
docker compose up --build
```

A API fica em http://localhost:7000 (documentação em http://localhost:7000/docs) e o Postgres em localhost:5545 (usuário `postgres`, senha `postgres`, banco `api_python`).

## Endpoints

| Método | Rota | Descrição |
| ------ | ---- | --------- |
| POST | /users | Criar usuário |
| GET | /users | Listar usuários |
| GET | /users/{id} | Buscar usuário por id |
| PUT | /users/{id} | Atualizar usuário |
| DELETE | /users/{id} | Remover usuário |
