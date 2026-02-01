from flask import Flask, jsonify, request
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "Microservicio de Alertas",
        "version": "1.0.0"
    })

@app.route('/api/alerts/send', methods=['GET'])
def service_info():
    return jsonify({
        "service": "Microservicio de Alertas",
        "version": "1.0.0",
        "status": "active"
    })

@app.route('/api/alerts/send', methods=['POST'])
def send_alert():
    data = request.get_json()
    print(f"Datos recibidos: {data}")
    
    # Simulación de envío exitoso por ahora
    return jsonify({
        "success": True,
        "message": "Alerta enviada exitosamente",
        "alert_id": "test-123",
        "channels_sent": ["WHATSAPP"]
    })

if __name__ == '__main__':
    print("🚀 Iniciando servidor simple...")
    app.run(host='0.0.0.0', port=5000, debug=True)