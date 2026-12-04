# Architecture
React/TS (Vite, Tailwind, shadcn, Recharts) -> FastAPI REST -> service layer (deterministic rules) -> PostgreSQL; Redis for cache/jobs.
Layers: api (routers, RBAC deps) / services (business rules, transactions) / models / agents (LangGraph) / adapters (PLC, OPC UA, MQTT; simulator first).
Flow: Customer PO -> Data Entry Agent -> Sales Order -> MRP -> Requisition -> PO -> Receipt (lots) -> MES work order -> Execution -> Inspection -> FG -> Dispatch -> Invoice -> AR.
Governance: agents call controlled service APIs only; reporting agent uses a read-only DB role and a SELECT-only, allow-listed SQL validator; high-risk actions create approval records; idempotency keys on automated writes; everything audited.
