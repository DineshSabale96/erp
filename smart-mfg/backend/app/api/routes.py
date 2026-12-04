from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, model_validator
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..db import get_db
from ..models.core import User, Item, AuditLog
from ..core.security import verify_password, make_token
from .deps import current_user, require, audit

router = APIRouter(prefix="/api/v1")

class LoginIn(BaseModel):
    username: str
    password: str

@router.post("/auth/login")
def login(body: LoginIn, db: Session = Depends(get_db)):
    u = db.scalar(select(User).where(User.username == body.username))
    if not u or not u.is_active or not verify_password(body.password, u.password_hash):
        raise HTTPException(401, "Invalid credentials")
    return {"access_token": make_token(u.id), "token_type": "bearer"}

@router.get("/auth/me")
def me(u: User = Depends(current_user)):
    return {"id": u.id, "username": u.username, "full_name": u.full_name,
            "role": u.role.name, "permissions": u.role.permissions, "plant_id": u.plant_id}

class ItemIn(BaseModel):
    code: str = Field(min_length=1, max_length=40)
    description: str
    uom: str = "EA"
    item_type: str = Field(pattern="^(RAW|WIP|FG|SPARE)$")
    lot_controlled: bool = False
    serial_controlled: bool = False
    std_cost: float = Field(ge=0, default=0)
    min_qty: float = Field(ge=0, default=0)
    max_qty: float = Field(ge=0, default=0)
    @model_validator(mode="after")
    def _chk(self):
        if self.max_qty < self.min_qty:
            raise ValueError("max_qty must be >= min_qty")
        return self

@router.get("/items")
def list_items(skip: int = 0, limit: int = 50, u: User = Depends(require("inventory", "view")),
               db: Session = Depends(get_db)):
    rows = db.scalars(select(Item).where(Item.org_id == u.org_id).order_by(Item.code)
                      .offset(skip).limit(min(limit, 200))).all()
    return [{"id": i.id, "code": i.code, "description": i.description, "uom": i.uom,
             "item_type": i.item_type, "lot_controlled": i.lot_controlled} for i in rows]

@router.post("/items", status_code=201)
def create_item(body: ItemIn, u: User = Depends(require("inventory", "create")), db: Session = Depends(get_db)):
    if db.scalar(select(Item.id).where(Item.org_id == u.org_id, Item.code == body.code)):
        raise HTTPException(409, "Item code already exists")
    it = Item(org_id=u.org_id, **body.model_dump())
    db.add(it); db.flush()
    audit(db, u, "create", "item", it.id, {"code": it.code})
    db.commit()
    return {"id": it.id, "code": it.code}

@router.get("/audit-logs")
def audit_logs(limit: int = 100, u: User = Depends(require("audit", "view")), db: Session = Depends(get_db)):
    rows = db.scalars(select(AuditLog).where(AuditLog.org_id == u.org_id)
                      .order_by(AuditLog.id.desc()).limit(min(limit, 500))).all()
    return [{"id": r.id, "user_id": r.user_id, "action": r.action, "entity": r.entity,
             "entity_id": r.entity_id, "at": r.created_at.isoformat()} for r in rows]
