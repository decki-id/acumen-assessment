# Tenant Ledger Support API
- Build: `docker build -t tenant-ledger-support .`
- Run (Swagger at `http://localhost:8000/`): `docker run --rm -p 8000:8000 tenant-ledger-support`
- Smoke check: `curl http://localhost:8000/api/v1/firms/northbridge-advisory/clients/clt_7f3a2e/support-summary`
- Tests: No automated test suite is included yet.
