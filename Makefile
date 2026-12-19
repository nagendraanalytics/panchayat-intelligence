.PHONY: db-init seed-demo dev-api dev-web test lint

db-init:
docker compose exec -T postgres psql -U postgres -d panchayat -f /db/init/01_extensions.sql
docker compose exec -T postgres psql -U postgres -d panchayat -f /db/init/02_schema.sql
docker compose exec -T postgres psql -U postgres -d panchayat -f /db/init/03_rls.sql

seed-demo:
cd backend && python scripts/seed_tenant.py && python scripts/seed_gp.py

dev-api:
cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-web:
cd frontend && npm run dev

test:
cd backend && pytest -v