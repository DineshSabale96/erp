# API (base /api/v1, Bearer JWT, live docs at /docs)
POST /auth/login | GET /auth/me | GET,POST /items (inventory.view/create) | GET /audit-logs (audit.view) | GET /health
Convention: each module exposes list/create/get/update/transition endpoints guarded by require(module, action).
