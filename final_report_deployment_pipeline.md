# Deployment Pipeline – LawVriksh Credit Management API (Textual Only)

## 1. Environments
- **Dev**: Local SQLite or shared Postgres; hot-reload with Uvicorn.
- **Staging**: Managed Postgres (e.g., RDS), read replica optional; preview deployments.
- **Prod**: Managed Postgres, multi-AZ; horizontal app scaling with containers.

## 2. CI (GitHub Actions)
- Triggers: on PR and main branch push.
- Jobs:
  1) Lint & Security: `ruff`/`flake8`, `pip-audit`.
  2) Tests: unit tests (PyTest) for CRUD and endpoints.
  3) Build: Docker image with pinned deps.
  4) Push: to container registry (GHCR/ECR/GCR).

## 3. CD
- Staging deploy on PR merge:
  - Apply DB migrations (future: Alembic).
  - Run container on ECS/EKS/Cloud Run/VM with systemd.
  - Run smoke tests: health check `/docs` reachable.
- Prod deploy (manual approval):
  - Rolling update (min 2 tasks).
  - DB backups enabled; point-in-time recovery.

## 4. Configuration
- Secrets in managed store (AWS Secrets Manager/GCP Secret Manager).
- ENV:
  - `DATABASE_URL`
- Observability:
  - Structured logs (JSON) -> CloudWatch/Stackdriver.
  - Metrics: request latency, error rates.
  - Alerts: p95 latency, 5xx, scheduler failures.

## 5. Database
- Postgres recommended (UTF-8, timezone UTC).
- Backups daily; retention 7–30 days.
- Flyway/Alembic later for versioned schema.
- For this assignment, `schema.sql` used for bootstrap.

## 6. Scaling & Resilience
- Stateless app containers behind a load balancer.
- Readiness/liveness probes.
- Graceful shutdown hooks to stop APScheduler.
- Horizontal scaling via CPU/latency metrics.

## 7. Security
- TLS everywhere (ALB/Ingress).
- WAF (rate limit, SQLi rules).
- Allowlist the DDL API to internal network or admin token.
- Principle of least privilege for DB user.

## 8. Release Management
- Semantic versions: `v1.0.x`.
- Changelog on each release.
- Rollback: redeploy previous image; DB rollback via backups if needed.

## 9. Runbook
- Incident steps: scale up, inspect logs, DB health, disable scheduler if runaway.
- On-call rotation and escalation policy.
