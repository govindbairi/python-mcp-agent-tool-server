# Python MCP Agent Tool Server

A standardized **Model Context Protocol (MCP)** server built in **Python** that exposes typed tools, read-only policy resources, schema validation, and audit logging so AI agents can interact with backend systems safely.

## Why I Built This
Connecting AI agents directly to internal APIs via custom wrapper functions creates duplicated code, weak validation, and scattered security rules across every agent. 

By exposing capabilities through a single **MCP Server**, any MCP-compliant agent or IDE client can discover and invoke tools over a unified protocol while keeping validation and audit logs centralized.

## Architecture Flow
```text
AI Clients & Agents (LangGraph / FastAPI / IDE)
                     │
                     ▼  (JSON-RPC over stdio / SSE)
┌──────────────────────────────────────────────────────────┐
│                Python MCP Tool Server                    │
│                                                          │
│  ┌─────────────────────┐      ┌───────────────────────┐  │
│  │  Read-Only Resource │      │      Typed Tools      │  │
│  │ • policy://sla-rules│      │ • create_ticket()     │  │
│  └─────────────────────┘      │ • query_ticket_metrics│  │
│                               └───────────┬───────────┘  │
│                                           ▼              │
│                        [Pydantic Validation & Audit Log] │
└──────────────────────────────────────────────────────────┘
```

## Project Structure
```text
python-mcp-agent-tool-server/
├── mcp_server.py       # FastMCP server with typed tools, read-only resources, and JSON audit logging
├── requirements.txt    # Dependencies (mcp, pydantic)
├── .gitignore          # Ignores Python cache, virtual environments, and generated audit logs
└── README.md           # Project documentation and setup guide
```

## Prerequisites
- **Python 3.10 or higher**
- **pip** (Python package manager)

## Installation & Quickstart

### 1. Clone the repository
```bash
git clone [https://github.com/](https://github.com/)<your-username>/python-mcp-agent-tool-server.git
cd python-mcp-agent-tool-server
```

### 2. Create and activate a virtual environment
**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run or inspect the MCP server
```bash
# Run directly over stdio transport
python mcp_server.py

# Or test interactively with the official MCP Inspector
npx @modelcontextprotocol/inspector python mcp_server.py
```

## Tech Stack
- **Language:** Python 3.10+
- **Protocol:** Model Context Protocol (`mcp` FastMCP SDK)
- **Validation & Logging:** Pydantic v2 & structured JSON audit logs
