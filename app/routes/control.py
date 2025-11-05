from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

router = APIRouter(tags=["Control ESP32"])

# Modelo del cuerpo de la petición
class Movimiento(BaseModel):
    accion: str

@router.post("/move")
async def mover_dispositivo(movimiento: Movimiento, request: Request):
    """
    Endpoint para recibir comandos desde Angular y enviarlos al ESP32.
    """
    print(f"Comando recibido: {movimiento.accion}")

    # Aquí podrías integrar con el ESP32 vía HTTP, MQTT o Serial
    # Por ahora, solo simulamos una respuesta de éxito:
    try:
        return {"status": "ok", "accion": movimiento.accion}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
