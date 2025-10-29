from pydantic import BaseModel, EmailStr
from typing import Optional

class EmpleadoBase(BaseModel):
    nombre: str
    correo: EmailStr
    telefono: Optional[str] = None
    rol_id: Optional[int] = None

class EmpleadoCreate(EmpleadoBase):
    pass

class EmpleadoResponse(EmpleadoBase):
    id: int

    class Config:
        orm_mode = True

