from fastapi import APIRouter

router = APIRouter(tags=["General"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"message": "¡Servicio corriendo correctamente!"}
