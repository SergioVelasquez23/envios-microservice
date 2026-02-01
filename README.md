# Microservicio de Alertas

Microservicio en Python para envío de alertas de stock, facturas y deudas por **WhatsApp** y **Email**, diseñado para integrarse con backends de Spring Boot.

## 🚀 Características

- **Envío por WhatsApp** usando Twilio
- **Envío por Email** usando SendGrid o SMTP
- **API REST** para integración con Spring Boot
- **Soporte para múltiples tipos de alertas**:
  - 📦 Stock bajo
  - 📄 Facturas próximas a vencer
  - 💳 Deudas vencidas
- **Validación robusta** de datos de entrada
- **Logging completo** para monitoreo
- **Health checks** para supervisión

## 📋 Requisitos

- Python 3.8+
- Cuenta de Twilio (para WhatsApp)
- Cuenta de SendGrid o configuración SMTP (para Email)

## 🛠 Instalación

### 1. Clonar y configurar el proyecto

```bash
# Navegar al directorio del proyecto
cd "envios microservice"

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar variables de entorno

```bash
# Copiar archivo de ejemplo
copy .env.example .env

# Editar .env con tus configuraciones
```

### Configuraciones requeridas en `.env`:

```env
# Twilio (para WhatsApp)
TWILIO_ACCOUNT_SID=tu_account_sid
TWILIO_AUTH_TOKEN=tu_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# SendGrid (opción 1 para email)
SENDGRID_API_KEY=tu_sendgrid_api_key
FROM_EMAIL=alertas@tuempresa.com

# SMTP (opción 2 para email)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=tu_email@gmail.com
SMTP_PASSWORD=tu_app_password

# Configuración del servidor
PORT=5000
HOST=0.0.0.0
```

## 🚀 Ejecución

### Modo desarrollo

```bash
python run.py
```

### Modo producción con Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

## 📡 API Endpoints

### Health Check
```http
GET /health
```

**Respuesta:**
```json
{
  "status": "healthy",
  "service": "Microservicio de Alertas",
  "version": "1.0.0",
  "configuration": {
    "twilio_configured": true,
    "email_configured": true
  }
}
```

### Información del servicio
```http
GET /api/alerts/send
```

### Enviar Alerta
```http
POST /api/alerts/send
Content-Type: application/json
```

**Body de ejemplo:**

#### Alerta de Stock
```json
{
  "tipo_alerta": "STOCK",
  "destinatario_whatsapp": "+5491234567890",
  "destinatario_email": "gerente@empresa.com",
  "canal": "BOTH",
  "datos": {
    "producto_id": "PROD001",
    "nombre_producto": "Monitor LED 24\"",
    "stock_actual": 5,
    "stock_minimo": 20,
    "proveedor": "TechSupplier SA"
  }
}
```

#### Alerta de Factura
```json
{
  "tipo_alerta": "FACTURA",
  "destinatario_email": "cobranzas@empresa.com",
  "canal": "EMAIL",
  "datos": {
    "factura_id": "FAC-2026-001",
    "cliente_id": "CLI001",
    "nombre_cliente": "Empresa Cliente SA",
    "monto": 15000.50,
    "fecha_vencimiento": "2026-02-15",
    "dias_vencimiento": 14
  }
}
```

#### Alerta de Deuda
```json
{
  "tipo_alerta": "DEUDA",
  "destinatario_whatsapp": "+5491234567890",
  "canal": "WHATSAPP",
  "datos": {
    "deuda_id": "DEUDA-001",
    "cliente_id": "CLI002",
    "nombre_cliente": "Cliente Moroso",
    "monto_deuda": 25000.75,
    "fecha_vencimiento": "2026-01-20",
    "dias_vencidos": 12
  }
}
```

**Respuesta exitosa:**
```json
{
  "success": true,
  "message": "Alerta enviada exitosamente por WHATSAPP, EMAIL",
  "alert_id": "uuid-generated-id",
  "channels_sent": ["WHATSAPP", "EMAIL"],
  "errors": null
}
```

## 🔌 Integración con Spring Boot

### 1. Agregar el cliente Java

Copia los archivos del directorio `examples/` a tu proyecto Spring Boot:
- `AlertMicroserviceClient.java`
- `NotificationController.java`

### 2. Configurar como Bean de Spring

```java
@Configuration
public class MicroserviceConfig {
    
    @Bean
    public AlertMicroserviceClient alertMicroserviceClient() {
        return new AlertMicroserviceClient();
    }
}
```

### 3. Usar en tus servicios

```java
@Service
public class InventoryService {
    
    @Autowired
    private AlertMicroserviceClient alertClient;
    
    public void checkStockLevels() {
        // Tu lógica de negocio
        if (stockActual < stockMinimo) {
            alertClient.sendStockAlert(
                "+5491234567890",           // WhatsApp
                "gerente@empresa.com",      // Email  
                "BOTH",                     // Canal
                producto.getId(),
                producto.getNombre(),
                producto.getStockActual(),
                producto.getStockMinimo(),
                producto.getProveedor()
            );
        }
    }
}
```

## 🧪 Testing

### Probar la API localmente

```bash
python test_api.py
```

### Ejemplos con curl

```bash
# Health check
curl -X GET http://localhost:5000/health

# Enviar alerta de stock
curl -X POST http://localhost:5000/api/alerts/send \
  -H "Content-Type: application/json" \
  -d '{
    "tipo_alerta": "STOCK",
    "destinatario_email": "test@example.com",
    "canal": "EMAIL",
    "datos": {
      "producto_id": "PROD001",
      "nombre_producto": "Producto de Prueba",
      "stock_actual": 5,
      "stock_minimo": 20,
      "proveedor": "Proveedor XYZ"
    }
  }'
```

## 📁 Estructura del Proyecto

```
envios microservice/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── alert_models.py      # Modelos Pydantic
│   ├── services/
│   │   ├── __init__.py
│   │   ├── alert_service.py     # Servicio principal
│   │   ├── whatsapp_service.py  # Servicio WhatsApp
│   │   └── email_service.py     # Servicio Email
│   └── routes/
│       ├── __init__.py
│       ├── alert_routes.py      # Endpoints de alertas
│       └── health_routes.py     # Health checks
├── examples/
│   ├── AlertMicroserviceClient.java    # Cliente Java
│   └── NotificationController.java     # Controlador Spring Boot
├── config.py                   # Configuraciones
├── run.py                     # Punto de entrada
├── test_api.py               # Script de testing
├── requirements.txt          # Dependencias Python
├── .env.example             # Ejemplo de variables de entorno
└── README.md               # Esta documentación
```

## 🔧 Configuraciones Adicionales

### Configuración de Twilio para WhatsApp

1. Crear cuenta en [Twilio](https://www.twilio.com/)
2. Obtener Account SID y Auth Token
3. Activar WhatsApp Sandbox para pruebas
4. Para producción: solicitar número de WhatsApp Business

### Configuración de SendGrid

1. Crear cuenta en [SendGrid](https://sendgrid.com/)
2. Generar API Key
3. Verificar dominio de envío
4. Configurar templates (opcional)

### Configuración SMTP (alternativa a SendGrid)

Para Gmail con App Password:
1. Activar verificación en 2 pasos
2. Generar App Password
3. Usar las credenciales en `SMTP_USERNAME` y `SMTP_PASSWORD`

## 🐳 Deploy con Docker (Opcional)

```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

```bash
# Construir imagen
docker build -t alertas-microservice .

# Ejecutar contenedor
docker run -p 5000:5000 --env-file .env alertas-microservice
```

## 📝 Logs

Los logs se guardan en:
- **Consola**: Para desarrollo
- **Archivo `app.log`**: Para producción

Niveles de log configurados:
- `INFO`: Operaciones exitosas
- `WARNING`: Configuraciones faltantes
- `ERROR`: Errores en envíos

## 🔒 Seguridad

- ✅ Validación de datos de entrada con Pydantic
- ✅ Sanitización de números de teléfono
- ✅ Variables de entorno para credenciales
- ✅ CORS configurado para Spring Boot
- ⚠️ **Recomendación**: Usar HTTPS en producción

## 🤝 Soporte

Para dudas o problemas:
1. Revisar logs en `app.log`
2. Verificar configuración de variables de entorno
3. Testear conectividad con Twilio/SendGrid

## 📊 Monitoreo

El endpoint `/health` puede ser usado para:
- **Kubernetes Liveness/Readiness Probes**
- **Load Balancer Health Checks**
- **Monitoreo con Prometheus**

---

**¡Microservicio listo para integrarse con tu backend de Spring Boot!** 🎉