import os
from decouple import config
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

class Config:
    """Configuración base del microservicio"""
    
    # Configuración Flask
    FLASK_ENV = config('FLASK_ENV', default='development')
    DEBUG = config('FLASK_DEBUG', default=True, cast=bool)
    
    # Configuración Twilio
    TWILIO_ACCOUNT_SID = config('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = config('TWILIO_AUTH_TOKEN')
    TWILIO_WHATSAPP_NUMBER = config('TWILIO_WHATSAPP_NUMBER')
    
    # Configuración SendGrid
    SENDGRID_API_KEY = config('SENDGRID_API_KEY')
    FROM_EMAIL = config('FROM_EMAIL')
    
    # Configuración SMTP alternativa
    SMTP_SERVER = config('SMTP_SERVER', default='smtp.gmail.com')
    SMTP_PORT = config('SMTP_PORT', default=587, cast=int)
    SMTP_USERNAME = config('SMTP_USERNAME')
    SMTP_PASSWORD = config('SMTP_PASSWORD')
    
    # Configuración del servidor
    PORT = config('PORT', default=5000, cast=int)
    HOST = config('HOST', default='0.0.0.0')
    
    # URL del backend Spring Boot
    SPRING_BOOT_URL = config('SPRING_BOOT_URL', default='http://localhost:8080')

class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True

class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False

config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig
}