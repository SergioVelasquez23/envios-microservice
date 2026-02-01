from flask import Flask
from flask_restful import Api
from flask_cors import CORS
from config import config_by_name
import os

def create_app(config_name=None):
    """Factory para crear la aplicación Flask"""
    
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])
    
    # Configurar CORS para permitir conexiones desde Spring Boot
    CORS(app, origins=["*"])
    
    # Configurar API
    api = Api(app)
    
    # Registrar blueprints
    from app.routes.alert_routes import AlertResource
    from app.routes.health_routes import HealthResource
    
    # Registrar recursos de API
    api.add_resource(HealthResource, '/health')
    api.add_resource(AlertResource, '/api/alerts/send')
    
    return app