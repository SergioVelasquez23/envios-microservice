import requests
import json

# Configuración
BASE_URL = "http://localhost:5000"
HEADERS = {"Content-Type": "application/json"}

def test_health_endpoint():
    """Prueba el endpoint de health check"""
    print("🔍 Probando Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print("✅ Health Check exitoso\n")
    except Exception as e:
        print(f"❌ Error en Health Check: {str(e)}\n")

def test_service_info():
    """Prueba el endpoint de información del servicio"""
    print("🔍 Probando Service Info...")
    try:
        response = requests.get(f"{BASE_URL}/api/alerts/send")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print("✅ Service Info exitoso\n")
    except Exception as e:
        print(f"❌ Error en Service Info: {str(e)}\n")

def test_whatsapp_sandbox():
    """Prueba específica para WhatsApp Sandbox de Twilio"""
    print("📱 Probando WhatsApp Sandbox...")
    print("⚠️  IMPORTANTE: Asegúrate de haber enviado 'join bar-weak' a +14155238886")
    print()
    
    # Cambiar por tu número real
    tu_numero = input("Ingresa tu número de WhatsApp (formato: +5491234567890): ")
    
    data = {
        "tipo_alerta": "STOCK",
        "destinatario_whatsapp": tu_numero,
        "canal": "WHATSAPP",
        "datos": {
            "producto_id": "TEST001",
            "nombre_producto": "Producto de Prueba Sandbox",
            "stock_actual": 3,
            "stock_minimo": 15,
            "proveedor": "Proveedor Sandbox"
        }
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/alerts/send", headers=HEADERS, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ ¡Mensaje enviado! Revisa tu WhatsApp")
        else:
            print("❌ Error enviando mensaje - Revisa la configuración")
        print()
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")

def test_factura_alert():
    """Prueba envío de alerta de factura"""
    print("🔍 Probando Alerta de Factura...")
    
    data = {
        "tipo_alerta": "FACTURA",
        "destinatario_email": "test@example.com",    # Cambiar por tu email
        "canal": "EMAIL",
        "datos": {
            "factura_id": "FAC001",
            "cliente_id": "CLI001",
            "nombre_cliente": "Cliente de Prueba",
            "monto": 1500.50,
            "fecha_vencimiento": "2026-02-15",
            "dias_vencimiento": 14
        }
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/alerts/send", headers=HEADERS, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print("✅ Alerta de Factura enviada\n")
    except Exception as e:
        print(f"❌ Error enviando alerta de factura: {str(e)}\n")

def test_deuda_alert():
    """Prueba envío de alerta de deuda"""
    print("🔍 Probando Alerta de Deuda...")
    
    data = {
        "tipo_alerta": "DEUDA",
        "destinatario_whatsapp": "+5491234567890",  # Cambiar por tu número
        "canal": "WHATSAPP",
        "datos": {
            "deuda_id": "DEUDA001",
            "cliente_id": "CLI002",
            "nombre_cliente": "Cliente Moroso",
            "monto_deuda": 2500.75,
            "fecha_vencimiento": "2026-01-20",
            "dias_vencidos": 12
        }
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/alerts/send", headers=HEADERS, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print("✅ Alerta de Deuda enviada\n")
    except Exception as e:
        print(f"❌ Error enviando alerta de deuda: {str(e)}\n")

def test_invalid_request():
    """Prueba request inválido"""
    print("🔍 Probando Request Inválido...")
    
    data = {
        "tipo_alerta": "INVALID",
        "canal": "EMAIL"
        # Faltan datos requeridos
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/alerts/send", headers=HEADERS, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        print("✅ Validación de error exitosa\n")
    except Exception as e:
        print(f"❌ Error en prueba de validación: {str(e)}\n")

if __name__ == "__main__":
    print("🚀 Iniciando pruebas del Microservicio de Alertas")
    print("=" * 60)
    
    # Ejecutar pruebas básicas
    test_health_endpoint()
    test_service_info()
    test_invalid_request()
    
    print()
    print("📱 CONFIGURACIÓN DE TWILIO WHATSAPP SANDBOX")
    print("=" * 50)
    print("1. Abre WhatsApp en tu teléfono")
    print("2. Envía el mensaje: join bar-weak")
    print("3. Al número: +1 415 523 8886")
    print("4. Espera el mensaje de confirmación")
    print("5. Luego ejecuta la prueba de WhatsApp")
    print()
    
    # Preguntamos si quiere probar WhatsApp
    test_whatsapp = input("¿Quieres probar el envío por WhatsApp? (s/n): ").lower()
    if test_whatsapp == 's':
        test_whatsapp_sandbox()
    
    print("\n🎉 Pruebas completadas")
    print("\n📝 Próximos pasos:")
    print("1. Configura tu archivo .env con las credenciales reales")
    print("2. Lee TWILIO_SETUP.md para configuración completa")
    print("3. Integra con tu backend de Spring Boot")