from pydantic import BaseModel, validator
from typing import Optional, List
from enum import Enum

class AlertType(str, Enum):
    """Tipos de alerta disponibles"""
    STOCK = "STOCK"
    FACTURA = "FACTURA"
    DEUDA = "DEUDA"

class NotificationChannel(str, Enum):
    """Canales de notificación disponibles"""
    WHATSAPP = "WHATSAPP"
    EMAIL = "EMAIL"
    BOTH = "BOTH"
    WHATSAPP_MULTIPLE = "WHATSAPP_MULTIPLE"
    WHATSAPP_GROUP = "WHATSAPP_GROUP"

class AlertRequest(BaseModel):
    """Modelo para solicitud de alerta"""
    tipo_alerta: AlertType
    destinatario_whatsapp: Optional[str] = None
    destinatarios_whatsapp: Optional[List[str]] = None
    grupo_whatsapp: Optional[str] = None
    destinatario_email: Optional[str] = None
    canal: NotificationChannel
    datos: dict
    
    @validator('destinatario_whatsapp')
    def validate_whatsapp(cls, v, values):
        canal = values.get('canal')
        if canal == NotificationChannel.WHATSAPP and not v:
            raise ValueError('Número de WhatsApp es requerido para canal WHATSAPP')
        return v
    
    @validator('destinatarios_whatsapp')
    def validate_whatsapp_multiple(cls, v, values):
        canal = values.get('canal')
        if canal == NotificationChannel.WHATSAPP_MULTIPLE and (not v or len(v) == 0):
            raise ValueError('Lista de números de WhatsApp es requerida para canal WHATSAPP_MULTIPLE')
        return v
    
    @validator('grupo_whatsapp')
    def validate_whatsapp_group(cls, v, values):
        canal = values.get('canal')
        if canal == NotificationChannel.WHATSAPP_GROUP and not v:
            raise ValueError('ID del grupo de WhatsApp es requerido para canal WHATSAPP_GROUP')
        return v
    
    @validator('destinatario_email')
    def validate_email(cls, v, values):
        if values.get('canal') in [NotificationChannel.EMAIL, NotificationChannel.BOTH] and not v:
            raise ValueError('Email es requerido para este canal')
        return v

class StockAlert(BaseModel):
    """Modelo específico para alertas de stock"""
    producto_id: str
    nombre_producto: str
    stock_actual: int
    stock_minimo: int
    proveedor: Optional[str] = None

class FacturaAlert(BaseModel):
    """Modelo específico para alertas de facturas"""
    factura_id: str
    cliente_id: str
    nombre_cliente: str
    monto: float
    fecha_vencimiento: str
    dias_vencimiento: int

class DeudaAlert(BaseModel):
    """Modelo específico para alertas de deudas"""
    deuda_id: str
    cliente_id: str
    nombre_cliente: str
    monto_deuda: float
    fecha_vencimiento: str
    dias_vencidos: int

class AlertResponse(BaseModel):
    """Modelo para respuesta de alerta"""
    success: bool
    message: str
    alert_id: Optional[str] = None
    channels_sent: List[str] = []
    errors: Optional[List[str]] = None