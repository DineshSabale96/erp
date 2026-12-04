# Database Schema
Implemented: organizations, plants, departments, roles, users, audit_logs, item_categories, items, customers, suppliers, warehouses, inventory_transactions.
Planned: requisitions, POs, receipts, sales orders, BOMs, routings, work centers, machines, production/work orders + operations, lots, serials, inspections, defects, maintenance, downtime, shifts, workstations, telemetry, invoices, ledger, reconciliation, ai_executions, ai_alerts, approvals, documents.
Rules: org_id + plant_id on transactional tables (indexed); FKs enforced; on-hand = SUM of append-only inventory transactions.
