# Smart Manufacturing ERP + MES Platform (ABC Automotive Components Pvt. Ltd.)
Original ERP (EBS-style) + MES (Apriso-style) + multi-agent AI platform.

## Quick start
    cp .env.example .env
    docker compose up --build      # API docs: http://localhost:8000/docs
Local: `cd backend && pip install -r requirements.txt && DATABASE_URL=sqlite:///dev.db uvicorn app.main:app --reload`

## Demo logins (seed data, password `Demo@1234`)
admin (Super Admin), plant.mgr (Plant Manager), inv.mgr (Inventory Manager), qa.eng (Quality Engineer), auditor (Auditor)

## Status
See docs/DEVELOPMENT_ROADMAP.md. Phase 1 done; Phase 2 core backend (auth, RBAC, audit, item master) implemented.
AI agents will run in labeled DEMO MODE (deterministic) unless an LLM provider + key is configured.

## Assumptions
One DB with org_id/plant_id on transactional tables; role permissions stored as JSON matrix (module -> actions);
LLM access via a provider interface; agents write only through service APIs, never directly to tables.
