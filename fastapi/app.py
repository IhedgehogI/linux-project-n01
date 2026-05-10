from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="fastapi.lab service",
    description="Educational FastAPI service for Linux Project N01",
)

STUDENT = {
    "name": "Semen Karpitsky",
    "team": "Linux Lab Batch",
    "lab_id": "Project-01",
}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return """
    <!doctype html>
    <html lang="en">
      <head><meta charset="utf-8"><title>fastapi.lab</title></head>
      <body style="font-family: sans-serif; padding: 24px;">
        <h1>FastAPI Service</h1>
        <p>Modern API service behind Nginx reverse proxy.</p>
        <p>Open docs at <code>/docs</code>.</p>
      </body>
    </html>
    """


@app.get("/health")
def health() -> dict[str, str]:
    return {"app": "fastapi-service", "lab": "Project-01", "status": "ok"}


@app.get("/api/student")
def student() -> dict[str, str]:
    return STUDENT


@app.get("/api/services")
def services() -> dict[str, list[str]]:
    return {
        "services": [
            "Swagger docs",
            "Student metadata",
            "Health status",
        ]
    }

