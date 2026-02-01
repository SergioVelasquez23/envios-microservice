from twilio.rest import Client
from flask import current_app
import logging

logger = logging.getLogger(__name__)

class WhatsAppService:
    """Servicio para envío de mensajes por WhatsApp usando Twilio"""
    
    def __init__(self):
        self.account_sid = current_app.config['TWILIO_ACCOUNT_SID']
        self.auth_token = current_app.config['TWILIO_AUTH_TOKEN']
        self.from_number = current_app.config['TWILIO_WHATSAPP_NUMBER']
        self.client = Client(self.account_sid, self.auth_token)
    
    def send_stock_alert(self, to_number: str, data: dict) -> dict:
        """Envía alerta de stock por WhatsApp"""
        try:
            message = self._create_stock_message(data)
            return self._send_message(to_number, message)
        except Exception as e:
            logger.error(f"Error enviando alerta de stock por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_factura_alert(self, to_number: str, data: dict) -> dict:
        """Envía alerta de factura por WhatsApp"""
        try:
            message = self._create_factura_message(data)
            return self._send_message(to_number, message)
        except Exception as e:
            logger.error(f"Error enviando alerta de factura por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_deuda_alert(self, to_number: str, data: dict) -> dict:
        """Envía alerta de deuda por WhatsApp"""
        try:
            message = self._create_deuda_message(data)
            return self._send_message(to_number, message)
        except Exception as e:
            logger.error(f"Error enviando alerta de deuda por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_alert_to_multiple(self, phone_numbers: list, alert_type: str, data: dict) -> dict:
        """Envía alerta a múltiples números de WhatsApp"""
        try:
            if alert_type == "STOCK":
                message = self._create_stock_message(data)
            elif alert_type == "FACTURA":
                message = self._create_factura_message(data)
            elif alert_type == "DEUDA":
                message = self._create_deuda_message(data)
            else:
                return {"success": False, "error": "Tipo de alerta no soportado"}
            
            successful_sends = []
            failed_sends = []
            
            for phone_number in phone_numbers:
                result = self._send_message(phone_number, message)
                if result.get("success"):
                    successful_sends.append(phone_number)
                else:
                    failed_sends.append({"phone": phone_number, "error": result.get("error")})
            
            return {
                "success": len(successful_sends) > 0,
                "successful_sends": len(successful_sends),
                "failed_sends": len(failed_sends),
                "successful_numbers": successful_sends,
                "failed_numbers": failed_sends,
                "total_attempted": len(phone_numbers)
            }
            
        except Exception as e:
            logger.error(f"Error enviando alerta múltiple por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_alert_to_group(self, group_id: str, alert_type: str, data: dict) -> dict:
        """Envía alerta a un grupo de WhatsApp (requiere WhatsApp Business API)"""
        try:
            if alert_type == "STOCK":
                message = self._create_stock_message(data)
            elif alert_type == "FACTURA":
                message = self._create_factura_message(data)
            elif alert_type == "DEUDA":
                message = self._create_deuda_message(data)
            else:
                return {"success": False, "error": "Tipo de alerta no soportado"}
            
            # Para grupos, el formato es diferente
            if not group_id.startswith('whatsapp:'):
                group_id = f"whatsapp:{group_id}"
            
            return self._send_message(group_id, message)
            
        except Exception as e:
            logger.error(f"Error enviando alerta a grupo por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def _send_message(self, to_number: str, message: str) -> dict:
        """Método privado para enviar mensaje por WhatsApp"""
        try:
            # Asegurar formato correcto del número
            if not to_number.startswith('whatsapp:'):
                to_number = f"whatsapp:{to_number}"
            
            message_obj = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=to_number
            )
            
            logger.info(f"Mensaje de WhatsApp enviado exitosamente. SID: {message_obj.sid}")
            return {
                "success": True,
                "message_sid": message_obj.sid,
                "status": message_obj.status
            }
            
        except Exception as e:
            logger.error(f"Error enviando mensaje por WhatsApp: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def _create_stock_message(self, data: dict) -> str:
        """Crea mensaje para alerta de stock"""
        return f"""
🚨 *ALERTA DE STOCK BAJO* 🚨

📦 *Producto:* {data.get('nombre_producto', 'N/A')}
🆔 *ID:* {data.get('producto_id', 'N/A')}
📊 *Stock Actual:* {data.get('stock_actual', 0)} unidades
⚠️ *Stock Mínimo:* {data.get('stock_minimo', 0)} unidades
🏪 *Proveedor:* {data.get('proveedor', 'N/A')}

*¡Se requiere reposición inmediata!*
        """.strip()
    
    def _create_factura_message(self, data: dict) -> str:
        """Crea mensaje para alerta de factura"""
        return f"""
📄 *ALERTA DE FACTURA* 📄

🆔 *Factura:* {data.get('factura_id', 'N/A')}
👤 *Cliente:* {data.get('nombre_cliente', 'N/A')}
💰 *Monto:* ${data.get('monto', 0):.2f}
📅 *Vence en:* {data.get('dias_vencimiento', 0)} días
🗓️ *Fecha Vencimiento:* {data.get('fecha_vencimiento', 'N/A')}

*¡Revisar estado de pago!*
        """.strip()
    
    def _create_deuda_message(self, data: dict) -> str:
        """Crea mensaje para alerta de deuda"""
        return f"""
💳 *ALERTA DE DEUDA VENCIDA* 💳

🆔 *Deuda:* {data.get('deuda_id', 'N/A')}
👤 *Cliente:* {data.get('nombre_cliente', 'N/A')}
💰 *Monto:* ${data.get('monto_deuda', 0):.2f}
⏰ *Días Vencidos:* {data.get('dias_vencidos', 0)} días
🗓️ *Fecha Vencimiento:* {data.get('fecha_vencimiento', 'N/A')}

*¡Gestión de cobro requerida!*
        """.strip()