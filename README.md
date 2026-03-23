# Instant

A FastAPI backend powered by [Ollama](https://ollama.com) for running local AI models.

## Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy env file
cp .env.example .env

# 4. Pull a model in Ollama
ollama pull llama3

# 5. Run the server
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/docs` for the interactive Swagger UI.

## API Endpoints

| Method | Endpoint          | Description           |
|--------|-------------------|-----------------------|
| GET    | `/`               | Root check            |
| GET    | `/health`         | Health status         |
| POST   | `/api/v1/chat`    | Chat with Ollama      |
| GET    | `/api/v1/models`  | List available models |

## Deploy to Vercel

```bash
npm install -g vercel
vercel login
vercel .
```

## License

MIT
