# Architecture

Browser → FastAPI → Groq tool-calling agent → shared commerce functions → SQLite.
MCP client → authenticated Streamable HTTP /mcp → same commerce functions.

Users have salted PBKDF2 password hashes and random bearer tokens. Each cart, confirmation and order is scoped to the authenticated user. A preview stores an immutable cart snapshot and a five-minute, single-use confirmation ID. Placement checks ownership, expiry, unchanged cart, diet, allergens, restaurant status and budget inside a transaction. The agent cannot call placement as an LLM tool: the UI sends explicit confirmation. A time-based simulator advances order status every 30 seconds. Cancellation is allowed before preparation.

Menu descriptions are treated as untrusted data. Guardrails run in code regardless of model output. The app uses a single SQLite instance; use persistent storage and a single instance for this prototype. Production needs rate limits, stronger token lifecycle management, database migrations and a proper OAuth authorization server.
