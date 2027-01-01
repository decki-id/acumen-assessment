# Tenant Ledger Support API
- Build: `docker build -t tenant-ledger-support .`
- Run (Swagger at `http://localhost:8000/`): `docker run -d -t -p 8000:8000 --name tenant-ledger-support tenant-ledger-support`
- Tests: Use `northbridge-advisory` for the firm_id & `clt_7f3a2e` for the client_reference.
