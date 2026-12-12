import json
import logging
from datetime import datetime, timezone
from typing import Literal
from mcp.server.fastmcp import FastMCP
from pydantic import Field

# Configure structured audit logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[logging.FileHandler("mcp_audit.log"), logging.StreamHandler()],
)
logger = logging.getLogger("mcp-tool-server")

mcp = FastMCP("Enterprise Agent Tool Server")

# In-memory store for demonstration
TICKETS: list[dict] = []
SYSTEM_POLICIES = {
    "P1": "Escalate within 15 minutes to on-call infrastructure team.",
    "P2": "Respond within 2 hours during business operations.",
    "P3": "Standard queue triage within 24 hours.",
}


def audit_log(action: str, payload: dict, status: str) -> None:
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "action": action,
        "payload": payload,
        "status": status,
    }
    logger.info(json.dumps(record))


# =====================================================================
# 1. READ-ONLY RESOURCE (Agents inspect rules before taking action)
# =====================================================================
@mcp.resource("policy://sla-rules")
def get_sla_policies() -> str:
    """Returns official SLA escalation rules for incident triage."""
    audit_log("READ_RESOURCE", {"uri": "policy://sla-rules"}, "SUCCESS")
    return json.dumps(SYSTEM_POLICIES, indent=2)


# =====================================================================
# 2. TYPED TOOL 1: CREATE SUPPORT TICKET
# =====================================================================
@mcp.tool()
def create_ticket(
    title: str = Field(..., min_length=3, max_length=120, description="Short ticket summary"),
    priority: Literal["P1", "P2", "P3"] = Field(..., description="Incident priority level"),
    department: Literal["Infrastructure", "Billing", "Security"] = Field(..., description="Target team"),
) -> dict:
    """Creates a validated operational ticket with strict schema checks and audit logging."""
    ticket_id = f"TCK-{1000 + len(TICKETS) + 1}"
    ticket = {
        "ticket_id": ticket_id,
        "title": title,
        "priority": priority,
        "department": department,
        "sla_rule": SYSTEM_POLICIES[priority],
        "status": "OPEN",
    }
    TICKETS.append(ticket)
    audit_log("CREATE_TICKET", ticket, "SUCCESS")
    return ticket


# =====================================================================
# 3. TYPED TOOL 2: QUERY OPERATIONAL METRICS
# =====================================================================
@mcp.tool()
def query_ticket_metrics() -> dict:
    """Returns current ticket counts grouped by priority for agent decision-making."""
    summary = {
        "total_tickets": len(TICKETS),
        "open_p1": sum(1 for t in TICKETS if t["priority"] == "P1"),
        "open_p2": sum(1 for t in TICKETS if t["priority"] == "P2"),
        "open_p3": sum(1 for t in TICKETS if t["priority"] == "P3"),
    }
    audit_log("QUERY_METRICS", summary, "SUCCESS")
    return summary


if __name__ == "__main__":
    mcp.run(transport="stdio")
