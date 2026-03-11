"""MCP server for checking domain availability via the Porkbun API."""

import os
import re
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv(Path(__file__).resolve().parents[2] / ".env.local")

mcp = FastMCP("porkbun")

BASE_URL = "https://api.porkbun.com/api/json/v3"
TIMEOUT = 15


def _credentials() -> dict[str, str]:
    api_key = os.environ.get("PORKBUN_API_KEY", "")
    secret_key = os.environ.get("PORKBUN_SECRET_API_KEY", "")
    if not api_key or not secret_key:
        raise RuntimeError("PORKBUN_API_KEY and PORKBUN_SECRET_API_KEY must be set in .env.local")
    return {"apikey": api_key, "secretapikey": secret_key}


@mcp.tool()
def check_domain(domain: str) -> dict[str, Any]:
    """Check whether a domain name is available for purchase and return pricing.

    Args:
        domain: The domain to check (e.g. "example.com", "mysite.dev").

    Returns:
        A dict with availability status and pricing info. Key fields:
        - avail: whether the domain is available
        - pricing: registration and renewal prices (for a single year)
    """
    if not re.fullmatch(r"[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)+", domain):
        raise ValueError(f"Invalid domain name: {domain}")

    try:
        with httpx.Client(timeout=TIMEOUT) as client:
            resp = client.post(
                f"{BASE_URL}/domain/checkDomain/{domain}",
                json=_credentials(),
            )
            if resp.is_error:
                raise RuntimeError(f"Porkbun API error {resp.status_code}: {resp.text}")
            return resp.json()
    except httpx.TimeoutException as exc:
        raise RuntimeError(f"Request to Porkbun API timed out after {TIMEOUT}s") from exc
    except httpx.ConnectError as exc:
        raise RuntimeError("Failed to connect to Porkbun API") from exc


if __name__ == "__main__":
    mcp.run()
