# Roadmap
1. Planning/docs/scaffold - DONE
2. Core: auth, RBAC, audit, item master - backend DONE; frontend shell TODO
3. ERP: Inventory, Purchasing, Orders, Manufacturing, Quality, Maintenance, Finance, HR
4. MES: workstations, execution, reporting, traceability, inspection, telemetry simulator, downtime
5. Agents 1-10 (purpose, inputs, outputs, tools, rules, approvals, errors, logs, tests)
6. Integration + end-to-end scenario tests; 7. Pytest + Playwright; 8. CI/CD, AWS, security checklist, backups
Dependencies: Inventory -> Purchasing/Orders -> Manufacturing (MRP) -> MES -> Quality -> Finance; agents depend on module APIs.
