from flask import request, jsonify
from flask_restful import Resource
from app.services.alert_service import AlertService
from app.models.alert_models import AlertRequest, AlertResponse
from pydantic import ValidationError
import logging

logger = logging.getLogger(__name__)

class AlertResource(Resource):
    """Recurso REST para manejo de alertas"""
    
    def __init__(self):
        self.alert_service = AlertService()
    
    def post(self):
        """
        Envía una alerta por WhatsApp y/o Email
        
        Body JSON esperado:
        {
            "tipo_alerta": "STOCK|FACTURA|DEUDA",
            "destinatario_whatsapp": "+5491234567890",  // Opcional
            "destinatario_email": "usuario@example.com", // Opcional
            "canal": "WHATSAPP|EMAIL|BOTH",
            "datos": {
                // Datos específicos según el tipo de alerta
            }
        }
        """
        try:
            # Obtener datos del request
            data = request.get_json()
            
            if not data:
                return {
                    "success": False,
                    "message": "No se proporcionaron datos JSON",
                    "error": "Request body vacío"
                }, 400
            
            # Validar y crear modelo de request
            try:
                alert_request = AlertRequest(**data)
            except ValidationError as e:
                logger.warning(f"Error de validación en datos de alerta: {e}")
                return {
                    "success": False,
                    "message": "Datos de entrada inválidos",
                    "errors": [str(err) for err in e.errors()]
                }, 400
            
            # Procesar la alerta
            result = self.alert_service.send_alert(alert_request)
            
            # Preparar respuesta
            response_data = result.dict()
            
            # Determinar código de estado HTTP
            if result.success:
                status_code = 200
                logger.info(f"Alerta {result.alert_id} enviada exitosamente por {result.channels_sent}")
            else:
                status_code = 500 if not result.errors else 400
                logger.error(f"Error procesando alerta {result.alert_id}: {result.message}")
            
            return response_data, status_code
            
        except Exception as e:
            logger.error(f"Error inesperado en AlertResource.post: {str(e)}")
            return {
                "success": False,
                "message": "Error interno del servidor",
                "error": str(e)
            }, 500
    
    def get(self):
        """
        Endpoint de prueba para verificar que el servicio funciona
        """
        return {
            "service": "Microservicio de Alertas",
            "version": "1.0.0",
            "status": "active",
            "endpoints": {
                "send_alert": "POST /api/alerts/send",
                "health_check": "GET /health"
            },
            "supported_alert_types": ["STOCK", "FACTURA", "DEUDA"],
            "supported_channels": ["WHATSAPP", "EMAIL", "BOTH", "WHATSAPP_MULTIPLE", "WHATSAPP_GROUP"],
            "examples": {
                "single_whatsapp": {
                    "destinatario_whatsapp": "+5491234567890",
                    "canal": "WHATSAPP"
                },
                "multiple_whatsapp": {
                    "destinatarios_whatsapp": ["+5491234567890", "+5491987654321"],
                    "canal": "WHATSAPP_MULTIPLE"
                },
                "whatsapp_group": {
                    "grupo_whatsapp": "120363023434567890@g.us",
                    "canal": "WHATSAPP_GROUP"
                }
            }
        }, 200