from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import database, schemas
from ..crud import roles_crud
from sqlalchemy.orm import relationship

router = APIRouter(prefix="/roles", tags=["Roles"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[schemas.RolResponse])
def listar_roles(db: Session = Depends(get_db)):
    return roles_crud.get_roles(db)

@router.get("/{rol_id}", response_model=schemas.RolResponse)
def obtener_rol(rol_id: int, db: Session = Depends(get_db)):
    rol = roles_crud.get_rol_by_id(db, rol_id)
    if not rol:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    return rol

@router.post("/", response_model=schemas.RolResponse)
def crear_rol(rol: schemas.RolCreate, db: Session = Depends(get_db)):
    return roles_crud.create_rol(db, rol)

@router.put("/{rol_id}", response_model=schemas.RolResponse)
def actualizar_rol(rol_id: int, rol_actualizado: schemas.RolUpdate, db: Session = Depends(get_db)):
    rol = roles_crud.update_rol(db, rol_id, rol_actualizado)
    if not rol:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    return rol

@router.delete("/{rol_id}")
def eliminar_rol(rol_id: int, db: Session = Depends(get_db)):
    rol = roles_crud.delete_rol(db, rol_id)
    if not rol:
        raise HTTPException(status_code=404, detail="Rol no encontrado")
    return {"mensaje": "Rol eliminado correctamente"}

empleados = relationship("Empleado", back_populates="rol")
