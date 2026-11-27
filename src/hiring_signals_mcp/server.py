"""Stdio MCP server that proxies to the hosted Hiring Signals HTTP API."""
from __future__ import annotations

import os
from typing import Optional

import httpx
from mcp.server import MCPServer

API_URL = os.environ.get("HIRING_SIGNALS_API_URL", "https://api-production-47e35dbb.up.railway.app").rstrip("/")
API_KEY = os.environ.get("HIRING_SIGNALS_API_KEY", "").strip()

mcp = MCPServer(
    name="Hiring Signals",
    title="Hiring Signals",
    description="Live jobs from company career sites, with pay ranges and hiring velocity.",
    instructions=(
        "Search live job postings from company career boards (Greenhouse, Lever, Ashby). "
        f"Set HIRING_SIGNALS_API_KEY (free key from POST {API_URL}/v1/keys). "
        "1 credit per job returned; company_hiring costs 5 credits."
    ),
    website_url=API_URL,
    version="1.0.0",
)


def _client() -> httpx.Client:
    headers = {}
    if API_KEY:
        headers["X-API-Key"] = API_KEY
    return httpx.Client(base_url=API_URL, headers=headers, timeout=30)


def _get(path: str, params: dict | None = None) -> dict:
    with _client() as c:
        r = c.get(path, params={k: v for k, v in (params or {}).items() if v is not None})
        try:
            data = r.json()
        except Exception:
            return {"error": r.text[:300], "status": r.status_code}
        if r.status_code >= 400:
            return {"error": data.get("detail", data), "status": r.status_code}
        return data


@mcp.tool()
def get_status() -> dict:
    """Catalog health. No API key required."""
    r = _get("/health")
    if "error" in r:
        return r
    return {
        "ok": bool(r.get("healthy")),
        "open_jobs": r.get("open_jobs"),
        "boards_ok": r.get("boards_ok"),
        "last_sync_age_h": r.get("last_sync_age_h"),
        "docs": f"{API_URL}/docs",
        "signup": f"{API_URL}/#signup",
        "mcp": f"{API_URL}/mcp",
    }


@mcp.tool()
def search_jobs(
    q: Optional[str] = None,
    company: Optional[str] = None,
    remote: Optional[bool] = None,
    has_salary: Optional[bool] = None,
    posted_within_days: Optional[int] = None,
    include_closed: bool = False,
    limit: int = 25,
    offset: int = 0,
) -> dict:
    """Search live jobs. 1 credit per job returned. Requires HIRING_SIGNALS_API_KEY."""
    if not API_KEY:
        return {"error": f"Set HIRING_SIGNALS_API_KEY. Get a free key: POST {API_URL}/v1/keys"}
    return _get(
        "/v1/jobs/search",
        {
            "q": q,
            "company": company,
            "remote": remote,
            "has_salary": has_salary,
            "posted_within_days": posted_within_days,
            "include_closed": include_closed,
            "limit": limit,
            "offset": offset,
        },
    )


@mcp.tool()
def company_hiring(board: str) -> dict:
    """Hiring-velocity for one company board slug (e.g. 'stripe'). Costs 5 credits."""
    if not API_KEY:
        return {"error": f"Set HIRING_SIGNALS_API_KEY. Get a free key: POST {API_URL}/v1/keys"}
    return _get(f"/v1/companies/{board}/hiring")


@mcp.tool()
def get_credits() -> dict:
    """Remaining credit balance for HIRING_SIGNALS_API_KEY."""
    if not API_KEY:
        return {"error": f"Set HIRING_SIGNALS_API_KEY. Get a free key: POST {API_URL}/v1/keys"}
    return _get("/v1/credits")


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
