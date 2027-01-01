from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse

from app.api.routes.support import router as support_router

API_PREFIX = "/api/v1"


def create_app() -> FastAPI:
    application = FastAPI(
        title="Tenant Ledger Support API",
        description=(
            "A small in-memory example for looking up a limited client account "
            "summary within a firm."
        ),
        version="0.1.0",
        docs_url=None,
        redoc_url=None,
        openapi_url="/openapi.json",
    )
    application.include_router(support_router, prefix=API_PREFIX, tags=["Support"])

    @application.get("/", include_in_schema=False, response_class=HTMLResponse)
    async def swagger_ui() -> HTMLResponse:
        return get_swagger_ui_html(
            openapi_url=application.openapi_url or "/openapi.json",
            title=f"{application.title} - Swagger UI",
            swagger_ui_parameters={"defaultModelsExpandDepth": -1},
        )

    @application.get("/health", tags=["Health"], summary="Check service health")
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
