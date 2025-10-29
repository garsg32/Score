from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import SessionLocal
from app.crud import empleado_crud
from app.schemas.empleado_schema import EmpleadoCreate, EmpleadoResponse

router = APIRouter(prefix="/empleados", tags=["Empleados"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[EmpleadoResponse])
def listar_empleados(db: Session = Depends(get_db)):
    return empleado_crud.get_empleados(db)

@router.get("/{empleado_id}", response_model=EmpleadoResponse)
def obtener_empleado(empleado_id: int, db: Session = Depends(get_db)):
    empleado = empleado_crud.get_empleado(db, empleado_id)
    if not empleado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return empleado

@router.post("/", response_model=EmpleadoResponse)
def crear_empleado(empleado: EmpleadoCreate, db: Session = Depends(get_db)):
    return empleado_crud.create_empleado(db, empleado)

@router.put("/{empleado_id}", response_model=EmpleadoResponse)
def actualizar_empleado(empleado_id: int, data: EmpleadoCreate, db: Session = Depends(get_db)):
    empleado_actualizado = empleado_crud.update_empleado(db, empleado_id, data)
    if not empleado_actualizado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return empleado_actualizado

@router.delete("/{empleado_id}")
def eliminar_empleado(empleado_id: int, db: Session = Depends(get_db)):
    empleado_eliminado = empleado_crud.delete_empleado(db, empleado_id)
    if not empleado_eliminado:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return {"message": "Empleado eliminado correctamente"}

