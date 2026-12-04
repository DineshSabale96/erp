from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from ..db import get_db
from ..models.core import User, AuditLog
from ..core.security import decode_token
from ..core.rbac import allowed

bearer = HTTPBearer()

def current_user(cred: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)) -> User:
    try:
        uid = decode_token(cred.credentials)
    except Exception:
        raise HTTPException(401, "Invalid or expired token")
    u = db.get(User, uid)
    if not u or not u.is_active:
        raise HTTPException(401, "Unknown user")
    return u

def require(module: str, action: str):
    def dep(u: User = Depends(current_user)) -> User:
        if not allowed(u.role.permissions, module, action):
            raise HTTPException(403, f"Missing permission {module}.{action}")
        return u
    return dep

def audit(db: Session, u: User, action: str, entity: str, entity_id=None, detail=None):
    db.add(AuditLog(org_id=u.org_id, user_id=u.id, action=action, entity=entity,
                    entity_id=str(entity_id) if entity_id is not None else None, detail=detail))
