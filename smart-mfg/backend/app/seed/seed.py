from sqlalchemy import select
from ..db import SessionLocal, Base, engine
from ..models.core import (Organization, Plant, Department, Role, User, ItemCategory, Item,
                           Warehouse, Customer, Supplier)
from ..core.rbac import ROLE_PERMISSIONS
from ..core.security import hash_password

USERS = [("admin","Super Admin"),("plant.mgr","Plant Manager"),("inv.mgr","Inventory Manager"),
         ("qa.eng","Quality Engineer"),("auditor","Auditor")]
ITEMS = [("RM-STEEL-001","Forged Steel Billet","RAW","KG",True),("RM-ALU-002","Aluminium Ingot","RAW","KG",True),
         ("FG-ENG-HSG","Engine Housing","FG","EA",True),("FG-GEAR-SHAFT","Gear Shaft","FG","EA",True),
         ("FG-TRANS-ASSY","Transmission Assembly","FG","EA",False),("FG-PREC-BRKT","Precision Bracket","FG","EA",False)]

def run():
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        if db.scalar(select(Organization.id)):
            return
        org = Organization(name="ABC Automotive Components Pvt. Ltd."); db.add(org); db.flush()
        plant = Plant(org_id=org.id, code="PUNE", name="Pune Manufacturing Plant"); db.add(plant); db.flush()
        for d in ["Production","Quality","Maintenance","Stores","Purchase","Finance","HR"]:
            db.add(Department(plant_id=plant.id, name=d))
        roles = {n: Role(name=n, permissions=p) for n, p in ROLE_PERMISSIONS.items()}
        db.add_all(roles.values()); db.flush()
        for uname, rname in USERS:
            db.add(User(org_id=org.id, plant_id=plant.id, role_id=roles[rname].id, username=uname,
                        full_name=uname.replace(".", " ").title(), password_hash=hash_password("Demo@1234")))
        cat = ItemCategory(org_id=org.id, name="Automotive"); db.add(cat); db.flush()
        for c, d, t, u, lot in ITEMS:
            db.add(Item(org_id=org.id, category_id=cat.id, code=c, description=d, item_type=t, uom=u,
                        lot_controlled=lot, min_qty=100, max_qty=1000, std_cost=50))
        db.add(Warehouse(plant_id=plant.id, code="MAIN", name="Main Stores"))
        db.add(Customer(org_id=org.id, code="CUST-001", name="Demo Motors Ltd", email="po@demomotors.example", credit_limit=5000000))
        db.add(Supplier(org_id=org.id, code="SUP-001", name="Bharat Steel Suppliers"))
        db.commit()

if __name__ == "__main__":
    run()
