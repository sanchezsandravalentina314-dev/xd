"""
Punto de entrada de la API de MechApp.
Ejecutar con: uvicorn main:app --reload
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.settings import settings
from config.database import init_db
from middleware.error_handler import register_error_handlers

from routes import (
    auth_route,
    usuarios_route,
    propietarios_route,
    canchas_route,
    equipos_route,
    torneos_route,
    inscripciones_route,
    partidas_route,
    resultados_route,
    eventos_route,
    noticias_route,
    notificaciones_route,
    pagos_route,
    favoritos_route,
    reportes_route,
)

app = FastAPI(
    title=settings.APP_NAME,
    description="API para la digitalización de la gestión del tejo (Turmequé).",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_error_handlers(app)

# Registro de routers
app.include_router(auth_route.router)
app.include_router(usuarios_route.router)
app.include_router(propietarios_route.router)
app.include_router(canchas_route.router)
app.include_router(equipos_route.router)
app.include_router(torneos_route.router)
app.include_router(inscripciones_route.router)
app.include_router(partidas_route.router)
app.include_router(resultados_route.router)
app.include_router(eventos_route.router)
app.include_router(noticias_route.router)
app.include_router(notificaciones_route.router)
app.include_router(pagos_route.router)
app.include_router(favoritos_route.router)
app.include_router(reportes_route.router)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"mensaje": "MechApp API funcionando correctamente 🎯"}


@app.get("/health")
def health():
    return {"status": "ok"}
