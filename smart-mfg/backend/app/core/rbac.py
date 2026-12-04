ACTIONS = ["view","create","edit","approve","reject","delete","export","ai_action"]
MODULES = ["dashboard","inventory","purchasing","sales","manufacturing","quality","maintenance",
           "finance","hr","mes","ai","reports","approvals","admin","audit"]
ALL = set(ACTIONS)
RW = {"view","create","edit","export"}

def _m(**kw): return {k: sorted(v) for k, v in kw.items()}

ROLE_PERMISSIONS = {
  "Super Admin": {m: sorted(ALL) for m in MODULES},
  "ERP Administrator": {m: sorted(ALL - {"delete"}) for m in MODULES},
  "Plant Manager": {m: sorted({"view","approve","reject","export","ai_action"}) for m in MODULES if m != "admin"},
  "Production Manager": _m(dashboard={"view"}, manufacturing=RW|{"approve","ai_action"}, mes=RW|{"approve"}, inventory={"view"}, reports={"view","export"}, ai={"view","ai_action"}),
  "Production Supervisor": _m(dashboard={"view"}, manufacturing={"view","edit"}, mes=RW, ai={"view"}),
  "MES Operator": _m(mes={"view","edit"}),
  "Inventory Manager": _m(dashboard={"view"}, inventory=ALL-{"delete"}, purchasing={"view"}, reports={"view","export"}, ai={"view","ai_action"}),
  "Purchase Manager": _m(dashboard={"view"}, purchasing=ALL-{"delete"}, inventory={"view"}, reports={"view","export"}, ai={"view","ai_action"}),
  "Quality Engineer": _m(dashboard={"view"}, quality=RW|{"approve","reject"}, mes={"view"}, ai={"view","ai_action"}),
  "Maintenance Engineer": _m(dashboard={"view"}, maintenance=RW|{"approve"}, mes={"view"}),
  "Finance Manager": _m(dashboard={"view"}, finance=ALL-{"delete"}, sales={"view"}, purchasing={"view"}, reports={"view","export"}, ai={"view","ai_action"}),
  "HR Manager": _m(hr=ALL-{"delete"}, reports={"view","export"}),
  "Auditor": {m: ["view","export"] for m in MODULES},
}

def allowed(perms: dict, module: str, action: str) -> bool:
    return action in perms.get(module, [])
