from fastapi import FastAPI

SERVICE_NAME = "order-service"
SERVICE_VERSION = "0.1.0"

app = FastAPI(title="Order Service", version=SERVICE_VERSION)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness-проба: процесс жив и способен обрабатывать HTTP-запросы."""
    return {"status": "ok", "service": SERVICE_NAME, "version": SERVICE_VERSION}
