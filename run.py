from app import create_app
import logging
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Crear aplicación Flask
app = create_app()

if __name__ == '__main__':
    try:
        # Obtener configuración del puerto y host
        port = app.config.get('PORT', 5000)
        host = app.config.get('HOST', '0.0.0.0')
        debug = app.config.get('DEBUG', False)
        
        logger.info(f"Iniciando microservicio de alertas en {host}:{port}")
        logger.info(f"Modo debug: {debug}")
        logger.info(f"Ambiente: {app.config.get('FLASK_ENV', 'unknown')}")
        
        # Verificar configuraciones críticas
        if not (app.config.get('TWILIO_ACCOUNT_SID') and app.config.get('TWILIO_AUTH_TOKEN')):
            logger.warning("Configuración de Twilio no encontrada. WhatsApp no estará disponible.")
        
        if not (app.config.get('SENDGRID_API_KEY') or 
                (app.config.get('SMTP_USERNAME') and app.config.get('SMTP_PASSWORD'))):
            logger.warning("Configuración de email no encontrada. Email no estará disponible.")
        
        # Iniciar servidor
        app.run(
            host=host,
            port=port,
            debug=debug,
            threaded=True
        )
        
    except Exception as e:
        logger.error(f"Error iniciando el servidor: {str(e)}")
        raise