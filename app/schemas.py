"""
Schemas Pydantic para validação de dados
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProductBase(BaseModel):
    """Schema base para Produto"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    quantity: int = Field(default=0, ge=0)
    active: bool = True


class ProductCreate(ProductBase):
    """Schema para criação de Produto"""
    pass


class ProductUpdate(BaseModel):
    """Schema para atualização de Produto"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, ge=0)
    active: Optional[bool] = None


class ProductResponse(ProductBase):
    """Schema para resposta de Produto"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Schema para resposta de mensagem"""
    message: str


class ErrorResponse(BaseModel):
    """Schema para resposta de erro"""
    detail: str
    status_code: int
