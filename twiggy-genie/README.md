# Twiggy Genie

Food ordering prototype with a FastAPI commerce API, authenticated MCP endpoint and a web chat agent. See ARCHITECTURE.md.

## Run locally (Windows CMD)
Install Python 3.11+, then in this folder:
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
set GROQ_API_KEY=YOUR_KEY
set BASE_URL=http://localhost:8000
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```
Open http://localhost:8000. Sign up and chat. Groq API key is required for chat; never commit it. Without a key, API and MCP still work. Default model is llama-3.3-70b-versatile; override GROQ_MODEL if needed.

## MCP
POST /api/eval/token with JSON `{"diet":"veg","allergens":["peanuts"],"city":"Chennai","budget":500}`. Use returned token as `Authorization: Bearer TOKEN` on the remote Streamable HTTP endpoint `/mcp`. For a deployed server set BASE_URL to its HTTPS origin. Test using MCP Inspector with a bearer header. Tools: search_restaurants, get_menu, add_to_cart, view_cart, preview_order, place_order, track_order, cancel_order. Preview first; place_order requires confirmation_id and confirmed=true. Tokens from signup/login also work. Eval token endpoint is enabled by default for the challenge; disable with ENABLE_EVAL=false outside evaluation.

## Data
The bundled three dishes are **synthetic demo data**, NOT the official dataset. Download the challenge dataset separately. Normalize its JSON into arrays matching the schema below, then run `python import_data.py restaurants.json dishes.json`. Import clears carts, orders and confirmations. Restaurant IDs and dish IDs must be strings. No official dataset or official eval results are bundled.

Restaurant fields: id, name, city, cuisine, rating, open (boolean), distance_km. Dish fields: id, restaurant_id, name, price (number), diet (veg/jain/eggetarian/nonveg), allergens (array of strings), prep_time (minutes). Optional description and spice fields are retained. ETA = prep_time + 4 * distance_km. Normalize allergen names consistently. Verify all fields against the official dataset before submission.

## Evaluation
`python eval.py` runs 28 local diet/allergen smoke scenarios and reports violations and elapsed time. This is NOT the required official 25-intent end-to-end evaluation; implement and run it against the provided intents, and record actual success, constraint violations, tool calls, latency and cost here before submission. No fabricated scores.

## Limitations
Chat replies are not streamed; no preference memory or live push. The agent uses the same guarded commerce functions as MCP, rather than a remote MCP client. Validate with a real MCP client and test deployment before submission. The UI uses a confirmation button and displays tool traces and cart. The server uses SQLite and requires persistent disk. Deploy with HTTPS and environment secrets; keep the service available through the required date. This is a starter prototype, not a verified challenge submission.
