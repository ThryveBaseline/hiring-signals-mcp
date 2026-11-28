# Hiring Signals MCP

Free [Model Context Protocol](https://modelcontextprotocol.io) server for the [Hiring Signals API](https://api-production-47e35dbb.up.railway.app): live job postings from company career boards (Greenhouse, Lever, Ashby), with pay ranges and hiring velocity.

This repository is the public manifest and a stdio client. It does **not** contain the API's source code.

<!-- mcp-name: io.github.ThryveBaseline/hiring-signals -->

[![Hiring Signals MCP connector](https://glama.ai/mcp/connectors/io.github.ThryveBaseline/hiring-signals/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.ThryveBaseline/hiring-signals)


## Remote server (recommended)

Connect any MCP client to:

```
https://api-production-47e35dbb.up.railway.app/mcp
```

Transport: streamable HTTP. Send your API key as the `X-API-Key` header. Get a free key (100 credits, no card) with:

```bash
curl -s -X POST https://api-production-47e35dbb.up.railway.app/v1/keys \
  -H 'content-type: application/json' \
  -d '{"email":"you@company.com"}'
```

`get_status` works without a key. `search_jobs` allows a small anonymous preview so directory health checks succeed. For regular use, send a key.

### Cursor / Claude Desktop (remote)

```json
{
  "mcpServers": {
    "hiring-signals": {
      "url": "https://api-production-47e35dbb.up.railway.app/mcp",
      "headers": {
        "X-API-Key": "hs_your_key"
      }
    }
  }
}
```

## Stdio client (optional)

A local stdio process that calls the same hosted API:

```bash
uvx --from git+https://github.com/ThryveBaseline/hiring-signals-mcp hiring-signals-mcp
```

```json
{
  "mcpServers": {
    "hiring-signals": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/ThryveBaseline/hiring-signals-mcp", "hiring-signals-mcp"],
      "env": {
        "HIRING_SIGNALS_API_KEY": "hs_your_key"
      }
    }
  }
}
```

Optional env: `HIRING_SIGNALS_API_URL` (defaults to the production API).

## Tools

| Tool | Credits | Auth |
|---|---|---|
| `get_status` | 0 | none |
| `search_jobs` | 1 per job returned | key recommended (anonymous preview is limited) |
| `company_hiring` | 5 | API key |
| `get_credits` | 0 | API key |

## Pricing

100 free credits on signup, no card. Prepaid packs start at $19 for 10,000 jobs. Credits never expire. Details: [pricing](https://api-production-47e35dbb.up.railway.app/pricing) and [docs](https://api-production-47e35dbb.up.railway.app/docs).

## Registry

Official MCP Registry name: `io.github.ThryveBaseline/hiring-signals`
