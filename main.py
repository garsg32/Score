from fastapi import FastAPI
from .database import engine, Base
from .routes.roles_routes import router as roles_router
from .routes.empleados_routes import router as empleados_router
from fastapi import FastAPI
from app.routers import empleado_router
app.include_router(empleado_router.router)

app = FastAPI(title="Sistema Score")

# Importante: crear todas las tablas
Base.metadata.create_all(bind=engine)

# Rutas
app.include_router(roles_router, prefix="/roles", tags=["Roles"])
app.include_router(empleados_router, prefix="/empleados", tags=["Empleados"])

app = FastAPI()

@app.get("/")
def root():
    return {"message": "🚀 API funcionando correctamente"}

