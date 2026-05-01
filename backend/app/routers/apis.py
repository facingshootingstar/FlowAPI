"""FlowAPI — API management routes."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.database import get_all_apis, get_api, create_api, delete_api, APIEndpoint
import time, secrets

router = APIRouter()


class CreateAPIRequest(BaseModel):
    name: str
    description: str
    method: str = "GET"
    path: str
    category: str = "general"
    rate_limit: int = 100
    response_schema: dict = {}


class APIResponse(BaseModel):
    id: str
    name: str
    description: str
    method: str
    path: str
    rate_limit: int
    category: str
    version: str
    is_active: bool
    created_at: float


@router.get("/", response_model=list[APIResponse])
async def list_apis():
    """List all available APIs."""
    apis = get_all_apis()
    return [APIResponse(
        id=a.id, name=a.name, description=a.description, method=a.method,
        path=a.path, rate_limit=a.rate_limit, category=a.category,
        version=a.version, is_active=a.is_active, created_at=a.created_at,
    ) for a in apis]


@router.get("/{api_id}", response_model=APIResponse)
async def get_api_detail(api_id: str):
    """Get details of a specific API."""
    api = get_api(api_id)
    if not api:
        raise HTTPException(status_code=404, detail="API not found")
    return APIResponse(
        id=api.id, name=api.name, description=api.description, method=api.method,
        path=api.path, rate_limit=api.rate_limit, category=api.category,
        version=api.version, is_active=api.is_active, created_at=api.created_at,
    )


@router.post("/", response_model=APIResponse, status_code=201)
async def create_new_api(req: CreateAPIRequest):
    """Create a new API endpoint."""
    api_id = req.name.lower().replace(" ", "-") + "-" + secrets.token_hex(4)
    api = APIEndpoint(
        id=api_id, name=req.name, description=req.description,
        method=req.method.upper(), path=req.path, category=req.category,
        rate_limit=req.rate_limit, response_schema=req.response_schema,
    )
    created = create_api(api)
    return APIResponse(
        id=created.id, name=created.name, description=created.description,
        method=created.method, path=created.path, rate_limit=created.rate_limit,
        category=created.category, version=created.version,
        is_active=created.is_active, created_at=created.created_at,
    )


@router.delete("/{api_id}", status_code=204)
async def delete_api_endpoint(api_id: str):
    """Delete an API endpoint."""
    if not delete_api(api_id):
        raise HTTPException(status_code=404, detail="API not found")
