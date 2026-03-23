from app.main import app  # noqa: F401 — Vercel entry point

# Vercel looks for a variable called `app` at the module level.
# All routes, middleware, and config live in app/main.py.
