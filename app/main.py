from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import control

app = FastAPI(title="API Mesa Quirúrgica — ESP32 Controller")

# Configurar CORS (para conectar con Angular)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cambia esto al dominio del frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar las rutas
app.include_router(control.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Backend operativo ✅"}
