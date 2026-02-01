from flask_restful import Resource
from flask import current_app
import os

class HealthResource(Resource):
    """Recurso para health check del microservicio"""
    
    def get(self):
        """
        Health check endpoint
        Retorna el estado del microservicio
        """
        try:
            # Verificar configuraciones básicas
            config_status = {
                "twilio_configured": bool(current_app.config.get('TWILIO_ACCOUNT_SID') and 
                                        current_app.config.get('TWILIO_AUTH_TOKEN')),
                "email_configured": bool(current_app.config.get('SENDGRID_API_KEY') or 
                                       (current_app.config.get('SMTP_USERNAME') and 
                                        current_app.config.get('SMTP_PASSWORD'))),
                "environment": current_app.config.get('FLASK_ENV', 'unknown')
            }
            
            # Determinar estado general
            is_healthy = config_status["twilio_configured"] or config_status["email_configured"]
            
            response = {
                "status": "healthy" if is_healthy else "degraded",
                "service": "Microservicio de Alertas",
                "version": "1.0.0",
                "timestamp": "2026-02-01T00:00:00Z",
                "configuration": config_status,
                "capabilities": {
                    "whatsapp_alerts": config_status["twilio_configured"],
                    "email_alerts": config_status["email_configured"]
                }
            }
            
            status_code = 200 if is_healthy else 503
            
            return response, status_code
            
        except Exception as e:
            return {
                "status": "unhealthy",
                "service": "Microservicio de Alertas",
                "error": str(e),
                "timestamp": "2026-02-01T00:00:00Z"
            }, 500