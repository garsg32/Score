from sqlalchemy.orm import Session
from app.models.empleado import Empleado
from app.schemas.empleado_schema import EmpleadoCreate

def get_empleados(db: Session):
    return db.query(Empleado).all()

def get_empleado(db: Session, empleado_id: int):
    return db.query(Empleado).filter(Empleado.id == empleado_id).first()

def create_empleado(db: Session, empleado: EmpleadoCreate):
    nuevo_empleado = Empleado(**empleado.dict())
    db.add(nuevo_empleado)
    db.commit()
    db.refresh(nuevo_empleado)
    return nuevo_empleado

def update_empleado(db: Session, empleado_id: int, data: EmpleadoCreate):
    empleado = get_empleado(db, empleado_id)
    if not empleado:
        return None
    for key, value in data.dict().items():
        setattr(empleado, key, value)
    db.commit()
    db.refresh(empleado)
    return empleado

def delete_empleado(db: Session, empleado_id: int):
    empleado = get_empleado(db, empleado_id)
    if not empleado:
        return None
    db.delete(empleado)
    db.commit()
    return empleado

