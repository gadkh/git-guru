from ..schemas.health import HealthResponse, PingResponse

SERVICE_NAME = "webhook_service"
VERSION = "0.1.0"


def get_ping() -> PingResponse:
    return PingResponse(status="pong")


def health_check() -> HealthResponse:
    # TODO: Add logic to check DB connection
    # TODO: Add logic to check RabbitMQ connection

    return HealthResponse(
        status="healthy",
        service_name=SERVICE_NAME,
        version=VERSION
    )