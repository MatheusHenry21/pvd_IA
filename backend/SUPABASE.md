# Supabase (PostgreSQL)

O backend usa SQLite automaticamente quando nenhuma variável de banco é definida. Para usar o projeto Supabase:

1. Copie `backend/.env.example` para `backend/.env`.
2. Preencha `SUPABASE_DB_PASSWORD` localmente com a senha do banco.
3. Mantenha `DB_SSLMODE=require`.
4. Execute as migrações com `backend/.venv/Scripts/python.exe backend/manage.py migrate`.

Também é possível usar uma única `DATABASE_URL` no formato `postgresql://usuario:senha@host:porta/postgres`. Se a rede local não aceitar IPv6, use no painel Supabase a opção **Session pooler** e copie os parâmetros exibidos para o `.env`.

O arquivo `backend/.env` é ignorado pelo Git. Nunca coloque a senha em código, commit, screenshot ou mensagem de erro.
