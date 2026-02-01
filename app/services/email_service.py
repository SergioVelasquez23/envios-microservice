import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from flask import current_app
import logging

logger = logging.getLogger(__name__)

class EmailService:
    """Servicio para envío de emails usando SendGrid y SMTP"""
    
    def __init__(self):
        self.sendgrid_api_key = current_app.config.get('SENDGRID_API_KEY')
        self.from_email = current_app.config['FROM_EMAIL']
        self.smtp_server = current_app.config['SMTP_SERVER']
        self.smtp_port = current_app.config['SMTP_PORT']
        self.smtp_username = current_app.config.get('SMTP_USERNAME')
        self.smtp_password = current_app.config.get('SMTP_PASSWORD')
    
    def send_stock_alert(self, to_email: str, data: dict) -> dict:
        """Envía alerta de stock por email"""
        try:
            subject = f"🚨 Alerta de Stock Bajo - {data.get('nombre_producto', 'Producto')}"
            html_content = self._create_stock_email_html(data)
            text_content = self._create_stock_email_text(data)
            
            return self._send_email(to_email, subject, html_content, text_content)
        except Exception as e:
            logger.error(f"Error enviando alerta de stock por email: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_factura_alert(self, to_email: str, data: dict) -> dict:
        """Envía alerta de factura por email"""
        try:
            subject = f"📄 Alerta de Factura - {data.get('factura_id', 'N/A')}"
            html_content = self._create_factura_email_html(data)
            text_content = self._create_factura_email_text(data)
            
            return self._send_email(to_email, subject, html_content, text_content)
        except Exception as e:
            logger.error(f"Error enviando alerta de factura por email: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_deuda_alert(self, to_email: str, data: dict) -> dict:
        """Envía alerta de deuda por email"""
        try:
            subject = f"💳 Alerta de Deuda Vencida - {data.get('nombre_cliente', 'Cliente')}"
            html_content = self._create_deuda_email_html(data)
            text_content = self._create_deuda_email_text(data)
            
            return self._send_email(to_email, subject, html_content, text_content)
        except Exception as e:
            logger.error(f"Error enviando alerta de deuda por email: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def _send_email(self, to_email: str, subject: str, html_content: str, text_content: str) -> dict:
        """Método privado para enviar email usando SendGrid o SMTP"""
        
        # Intentar envío con SendGrid primero
        if self.sendgrid_api_key:
            return self._send_with_sendgrid(to_email, subject, html_content, text_content)
        
        # Fallback a SMTP si SendGrid no está disponible
        if self.smtp_username and self.smtp_password:
            return self._send_with_smtp(to_email, subject, html_content, text_content)
        
        return {"success": False, "error": "No hay configuración de email disponible"}
    
    def _send_with_sendgrid(self, to_email: str, subject: str, html_content: str, text_content: str) -> dict:
        """Envía email usando SendGrid"""
        try:
            message = Mail(
                from_email=self.from_email,
                to_emails=to_email,
                subject=subject,
                html_content=html_content
            )
            
            sg = SendGridAPIClient(api_key=self.sendgrid_api_key)
            response = sg.send(message)
            
            logger.info(f"Email enviado exitosamente vía SendGrid. Status: {response.status_code}")
            return {
                "success": True,
                "provider": "sendgrid",
                "status_code": response.status_code
            }
            
        except Exception as e:
            logger.error(f"Error enviando email vía SendGrid: {str(e)}")
            return {"success": False, "error": str(e), "provider": "sendgrid"}
    
    def _send_with_smtp(self, to_email: str, subject: str, html_content: str, text_content: str) -> dict:
        """Envía email usando SMTP"""
        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.smtp_username
            message["To"] = to_email
            
            # Crear partes del mensaje
            text_part = MIMEText(text_content, "plain")
            html_part = MIMEText(html_content, "html")
            
            message.attach(text_part)
            message.attach(html_part)
            
            # Crear conexión segura y enviar email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.smtp_username, self.smtp_password)
                server.sendmail(self.smtp_username, to_email, message.as_string())
            
            logger.info(f"Email enviado exitosamente vía SMTP")
            return {
                "success": True,
                "provider": "smtp"
            }
            
        except Exception as e:
            logger.error(f"Error enviando email vía SMTP: {str(e)}")
            return {"success": False, "error": str(e), "provider": "smtp"}
    
    def _create_stock_email_html(self, data: dict) -> str:
        """Crea contenido HTML para alerta de stock"""
        return f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; border-radius: 8px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <h2 style="color: #e74c3c; text-align: center; margin-bottom: 30px;">🚨 Alerta de Stock Bajo</h2>
                
                <div style="background-color: #f8f9fa; padding: 20px; border-radius: 6px; margin-bottom: 20px;">
                    <h3 style="color: #2c3e50; margin-top: 0;">Información del Producto</h3>
                    <p><strong>Producto:</strong> {data.get('nombre_producto', 'N/A')}</p>
                    <p><strong>ID:</strong> {data.get('producto_id', 'N/A')}</p>
                    <p><strong>Stock Actual:</strong> <span style="color: #e74c3c; font-weight: bold;">{data.get('stock_actual', 0)} unidades</span></p>
                    <p><strong>Stock Mínimo:</strong> {data.get('stock_minimo', 0)} unidades</p>
                    <p><strong>Proveedor:</strong> {data.get('proveedor', 'N/A')}</p>
                </div>
                
                <div style="background-color: #fff3cd; border-left: 4px solid #f39c12; padding: 15px; margin-bottom: 20px;">
                    <p style="margin: 0; font-weight: bold; color: #856404;">¡Se requiere reposición inmediata!</p>
                </div>
                
                <div style="text-align: center; margin-top: 30px;">
                    <p style="color: #7f8c8d; font-size: 12px;">Sistema de Alertas - Microservicio de Envíos</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _create_stock_email_text(self, data: dict) -> str:
        """Crea contenido texto para alerta de stock"""
        return f"""
ALERTA DE STOCK BAJO

Producto: {data.get('nombre_producto', 'N/A')}
ID: {data.get('producto_id', 'N/A')}
Stock Actual: {data.get('stock_actual', 0)} unidades
Stock Mínimo: {data.get('stock_minimo', 0)} unidades
Proveedor: {data.get('proveedor', 'N/A')}

¡Se requiere reposición inmediata!

---
Sistema de Alertas - Microservicio de Envíos
        """.strip()
    
    def _create_factura_email_html(self, data: dict) -> str:
        """Crea contenido HTML para alerta de factura"""
        return f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; border-radius: 8px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <h2 style="color: #3498db; text-align: center; margin-bottom: 30px;">📄 Alerta de Factura</h2>
                
                <div style="background-color: #f8f9fa; padding: 20px; border-radius: 6px; margin-bottom: 20px;">
                    <h3 style="color: #2c3e50; margin-top: 0;">Información de la Factura</h3>
                    <p><strong>Factura:</strong> {data.get('factura_id', 'N/A')}</p>
                    <p><strong>Cliente:</strong> {data.get('nombre_cliente', 'N/A')}</p>
                    <p><strong>Monto:</strong> <span style="color: #27ae60; font-weight: bold;">${data.get('monto', 0):.2f}</span></p>
                    <p><strong>Vence en:</strong> <span style="color: #e67e22; font-weight: bold;">{data.get('dias_vencimiento', 0)} días</span></p>
                    <p><strong>Fecha Vencimiento:</strong> {data.get('fecha_vencimiento', 'N/A')}</p>
                </div>
                
                <div style="background-color: #d1ecf1; border-left: 4px solid #17a2b8; padding: 15px; margin-bottom: 20px;">
                    <p style="margin: 0; font-weight: bold; color: #0c5460;">¡Revisar estado de pago!</p>
                </div>
                
                <div style="text-align: center; margin-top: 30px;">
                    <p style="color: #7f8c8d; font-size: 12px;">Sistema de Alertas - Microservicio de Envíos</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _create_factura_email_text(self, data: dict) -> str:
        """Crea contenido texto para alerta de factura"""
        return f"""
ALERTA DE FACTURA

Factura: {data.get('factura_id', 'N/A')}
Cliente: {data.get('nombre_cliente', 'N/A')}
Monto: ${data.get('monto', 0):.2f}
Vence en: {data.get('dias_vencimiento', 0)} días
Fecha Vencimiento: {data.get('fecha_vencimiento', 'N/A')}

¡Revisar estado de pago!

---
Sistema de Alertas - Microservicio de Envíos
        """.strip()
    
    def _create_deuda_email_html(self, data: dict) -> str:
        """Crea contenido HTML para alerta de deuda"""
        return f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; border-radius: 8px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <h2 style="color: #e74c3c; text-align: center; margin-bottom: 30px;">💳 Alerta de Deuda Vencida</h2>
                
                <div style="background-color: #f8f9fa; padding: 20px; border-radius: 6px; margin-bottom: 20px;">
                    <h3 style="color: #2c3e50; margin-top: 0;">Información de la Deuda</h3>
                    <p><strong>Deuda:</strong> {data.get('deuda_id', 'N/A')}</p>
                    <p><strong>Cliente:</strong> {data.get('nombre_cliente', 'N/A')}</p>
                    <p><strong>Monto:</strong> <span style="color: #e74c3c; font-weight: bold;">${data.get('monto_deuda', 0):.2f}</span></p>
                    <p><strong>Días Vencidos:</strong> <span style="color: #dc3545; font-weight: bold;">{data.get('dias_vencidos', 0)} días</span></p>
                    <p><strong>Fecha Vencimiento:</strong> {data.get('fecha_vencimiento', 'N/A')}</p>
                </div>
                
                <div style="background-color: #f8d7da; border-left: 4px solid #dc3545; padding: 15px; margin-bottom: 20px;">
                    <p style="margin: 0; font-weight: bold; color: #721c24;">¡Gestión de cobro requerida!</p>
                </div>
                
                <div style="text-align: center; margin-top: 30px;">
                    <p style="color: #7f8c8d; font-size: 12px;">Sistema de Alertas - Microservicio de Envíos</p>
                </div>
            </div>
        </body>
        </html>
        """
    
    def _create_deuda_email_text(self, data: dict) -> str:
        """Crea contenido texto para alerta de deuda"""
        return f"""
ALERTA DE DEUDA VENCIDA

Deuda: {data.get('deuda_id', 'N/A')}
Cliente: {data.get('nombre_cliente', 'N/A')}
Monto: ${data.get('monto_deuda', 0):.2f}
Días Vencidos: {data.get('dias_vencidos', 0)} días
Fecha Vencimiento: {data.get('fecha_vencimiento', 'N/A')}

¡Gestión de cobro requerida!

---
Sistema de Alertas - Microservicio de Envíos
        """.strip()