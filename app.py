"""Extension declaration, capabilities, health check for Informatica Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "informatica-connector",
    version="0.1.0",
    display_name="Informatica",
    icon="icon.svg",
    capabilities=["informatica:manage"],
    description="Official Imperal connector for Informatica (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

# Declared secrets (migrated from imperal.json for SDK 6.21.0 build parity)
ext.secret(name='informatica_connector_connections', description='Stored encrypted connections and credentials for informatica-connector', required=False)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("informatica_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Informatica connection(s) configured." if count else "Not connected yet."
    }
