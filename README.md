# porkbun-mcp

An MCP server for checking domain availability via the [Porkbun API](https://porkbun.com/api/json/v3/documentation).

## Setup

Requires Python 3.11+.

```bash
uv sync
```

Set your Porkbun API credentials in a `.env.local` file (two directories up from the project root, or adjust the path in `server.py`):

```
PORKBUN_API_KEY=your-api-key
PORKBUN_SECRET_API_KEY=your-secret-key
```

You can generate API keys at [porkbun.com/account/api](https://porkbun.com/account/api).

## Usage

Run the server:

```bash
uv run server.py
```

### Tools

- **check_domain** — Check whether a domain name is available for purchase and return pricing.
  - `domain` (str): The domain to check (e.g. `"example.com"`, `"mysite.dev"`).
