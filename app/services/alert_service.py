from app.services.whatsapp_service import WhatsAppService
from app.services.email_service import EmailService
from app.models.alert_models import AlertType, NotificationChannel, AlertRequest, AlertResponse
import logging
import uuid

logger = logging.getLogger(__name__)

class AlertService:
    """Servicio principal para gestión de alertas"""
    
    def __init__(self):
        self.whatsapp_service = WhatsAppService()
        self.email_service = EmailService()
    
    def send_alert(self, alert_request: AlertRequest) -> AlertResponse:
        """Envía alerta según el tipo y canal especificado"""
        
        alert_id = str(uuid.uuid4())
        channels_sent = []
        errors = []
        
        try:
            # Validar datos según tipo de alerta
            if not self._validate_alert_data(alert_request):
                return AlertResponse(
                    success=False,
                    message="Datos de alerta inválidos",
                    alert_id=alert_id,
                    errors=["Los datos proporcionados no son válidos para el tipo de alerta"]
                )
            
            # Enviar por WhatsApp si es necesario
            if alert_request.canal in [NotificationChannel.WHATSAPP, NotificationChannel.BOTH]:
                whatsapp_result = self._send_whatsapp_alert(
                    alert_request.destinatario_whatsapp,
                    alert_request.tipo_alerta,
                    alert_request.datos
                )
                
                if whatsapp_result.get("success"):
                    channels_sent.append("WHATSAPP")
                else:
                    errors.append(f"WhatsApp: {whatsapp_result.get('error', 'Error desconocido')}")
            
            # Enviar por WhatsApp a múltiples destinatarios
            elif alert_request.canal == NotificationChannel.WHATSAPP_MULTIPLE:
                whatsapp_result = self.whatsapp_service.send_alert_to_multiple(
                    alert_request.destinatarios_whatsapp,
                    alert_request.tipo_alerta.value,
                    alert_request.datos
                )
                
                if whatsapp_result.get("success"):
                    channels_sent.append("WHATSAPP_MULTIPLE")
                    # Agregar información detallada
                    if whatsapp_result.get("successful_sends"):
                        channels_sent.append(f"Enviado a {whatsapp_result['successful_sends']} números")
                else:
                    errors.append(f"WhatsApp Multiple: {whatsapp_result.get('error', 'Error desconocido')}")
            
            # Enviar por WhatsApp a grupo
            elif alert_request.canal == NotificationChannel.WHATSAPP_GROUP:
                whatsapp_result = self.whatsapp_service.send_alert_to_group(
                    alert_request.grupo_whatsapp,
                    alert_request.tipo_alerta.value,
                    alert_request.datos
                )
                
                if whatsapp_result.get("success"):
                    channels_sent.append("WHATSAPP_GROUP")
                else:
                    errors.append(f"WhatsApp Group: {whatsapp_result.get('error', 'Error desconocido')}")
            
            # Enviar por Email si es necesario
            if alert_request.canal in [NotificationChannel.EMAIL, NotificationChannel.BOTH]:
                email_result = self._send_email_alert(
                    alert_request.destinatario_email,
                    alert_request.tipo_alerta,
                    alert_request.datos
                )
                
                if email_result.get("success"):
                    channels_sent.append("EMAIL")
                else:
                    errors.append(f"Email: {email_result.get('error', 'Error desconocido')}")
            
            # Determinar el resultado general
            success = len(channels_sent) > 0
            message = self._generate_response_message(success, channels_sent, errors)
            
            logger.info(f"Alerta {alert_id} procesada. Canales exitosos: {channels_sent}")
            
            return AlertResponse(
                success=success,
                message=message,
                alert_id=alert_id,
                channels_sent=channels_sent,
                errors=errors if errors else None
            )
            
        except Exception as e:
            logger.error(f"Error procesando alerta {alert_id}: {str(e)}")
            return AlertResponse(
                success=False,
                message=f"Error interno del servidor: {str(e)}",
                alert_id=alert_id,
                errors=[str(e)]
            )
    
    def _send_whatsapp_alert(self, phone_number: str, alert_type: AlertType, data: dict) -> dict:
        """Envía alerta por WhatsApp según el tipo"""
        try:
            if alert_type == AlertType.STOCK:
                return self.whatsapp_service.send_stock_alert(phone_number, data)
            elif alert_type == AlertType.FACTURA:
                return self.whatsapp_service.send_factura_alert(phone_number, data)
            elif alert_type == AlertType.DEUDA:
                return self.whatsapp_service.send_deuda_alert(phone_number, data)
            else:
                return {"success": False, "error": "Tipo de alerta no soportado"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _send_email_alert(self, email: str, alert_type: AlertType, data: dict) -> dict:
        """Envía alerta por Email según el tipo"""
        try:
            if alert_type == AlertType.STOCK:
                return self.email_service.send_stock_alert(email, data)
            elif alert_type == AlertType.FACTURA:
                return self.email_service.send_factura_alert(email, data)
            elif alert_type == AlertType.DEUDA:
                return self.email_service.send_deuda_alert(email, data)
            else:
                return {"success": False, "error": "Tipo de alerta no soportado"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _validate_alert_data(self, alert_request: AlertRequest) -> bool:
        """Valida que los datos sean correctos según el tipo de alerta"""
        try:
            required_fields = self._get_required_fields(alert_request.tipo_alerta)
            
            for field in required_fields:
                if field not in alert_request.datos:
                    logger.warning(f"Campo requerido faltante: {field}")
                    return False
            
            return True
            
        except Exception as e:
            logger.error(f"Error validando datos de alerta: {str(e)}")
            return False
    
    def _get_required_fields(self, alert_type: AlertType) -> list:
        """Obtiene los campos requeridos según el tipo de alerta"""
        if alert_type == AlertType.STOCK:
            return ['producto_id', 'nombre_producto', 'stock_actual', 'stock_minimo']
        elif alert_type == AlertType.FACTURA:
            return ['factura_id', 'cliente_id', 'nombre_cliente', 'monto', 'fecha_vencimiento', 'dias_vencimiento']
        elif alert_type == AlertType.DEUDA:
            return ['deuda_id', 'cliente_id', 'nombre_cliente', 'monto_deuda', 'fecha_vencimiento', 'dias_vencidos']
        else:
            return []
    
    def _generate_response_message(self, success: bool, channels_sent: list, errors: list) -> str:
        """Genera mensaje de respuesta basado en el resultado"""
        if success:
            if len(channels_sent) == 1:
                return f"Alerta enviada exitosamente por {channels_sent[0]}"
            else:
                return f"Alerta enviada exitosamente por {', '.join(channels_sent)}"
        else:
            if errors:
                return f"Error enviando alerta: {'; '.join(errors)}"
            else:
                return "Error desconocido enviando alerta"