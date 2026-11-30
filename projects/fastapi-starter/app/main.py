from fastapi import FastAPI

app = FastAPI(title="FastAPI Starter")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
