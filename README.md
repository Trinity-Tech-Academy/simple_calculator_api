# Strategy Pattern Calculator API
 
A REST API over a calculator built with the **Strategy design pattern**.
Each arithmetic operation (add, subtract, multiply, divide, power, modulo,
square root) is an interchangeable strategy class behind a shared
`OperationStrategy` interface.
 
**Live interactive docs:** https://<your-app>.onrender.com/docs
 
## Architecture
 
- `calculator/strategy.py` — the `OperationStrategy` interface and each
  concrete operation
- `calculator/context.py` — `Calculator`, the context that delegates to
  the active strategy
- `calculator/registry.py` — `OperationRegistry`, mapping string keys to
  strategy instances
- `api/schemas.py` — Pydantic request/response models
- `api/dependencies.py` — dependency-injection provider for the shared
  `Calculator` instance
- `main.py` — FastAPI routes; depends only on the public `calculator` and
  `api` modules
 
`ValueError`s raised inside strategy classes (division by zero, negative
square root) are translated to `400` responses at the API boundary; an
unregistered operation key is translated to `404`. No validation logic is
duplicated between the strategy layer and the API layer.
 
## Endpoints
 
| Method | Path         | Purpose                          |
|--------|--------------|-----------------------------------|
| GET    | /operations  | List registered operation keys    |
| POST   | /compute     | Run a computation                 |
| GET    | /history     | View computation history          |
| DELETE | /history     | Clear computation history         |
 
## Running locally
 
\`\`\`bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
\`\`\`
 
Then visit http://localhost:8000/docs.
 
## Running tests
 
\`\`\`bash
pytest -v
\`\`\`
 
## Why the Strategy Pattern
 
See `docs/strategy-pattern-design.md` for the full design rationale,
including a UML diagram and a SOLID-principle-by-principle breakdown.
 
## Related project
 
A Streamlit UI built on this same `calculator` package is available at
[strategy-calculator-streamlit](<link>) — the same business logic, two
independent clients.