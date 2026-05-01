"""FlowAPI — API Key management routes."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.database import get_all_keys, create_key, revoke_key

router = APIRouter()


class CreateKeyRequest(BaseModel):
    name: str
    tier: str = "free"


class KeyResponse(BaseModel):
    key: str
    name: str
    tier: str
    is_active: bool
    usage_count: int
    created_at: float


@router.get("/", response_model=list[KeyResponse])
async def list_keys():
    """List all API keys."""
    return [KeyResponse(
        key=k.key, name=k.name, tier=k.tier, is_active=k.is_active,
        usage_count=k.usage_count, created_at=k.created_at,
    ) for k in get_all_keys()]


@router.post("/", response_model=KeyResponse, status_code=201)
async def create_api_key(req: CreateKeyRequest):
    """Generate a new API key."""
    k = create_key(req.name, req.tier)
    return KeyResponse(
        key=k.key, name=k.name, tier=k.tier, is_active=k.is_active,
        usage_count=k.usage_count, created_at=k.created_at,
    )


@router.delete("/{key}")
async def revoke_api_key(key: str):
    """Revoke an API key."""
    if not revoke_key(key):
        raise HTTPException(status_code=404, detail="Key not found")
    return {"status": "revoked"}
