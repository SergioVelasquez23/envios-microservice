# 🚀 PASOS RÁPIDOS DE CONFIGURACIÓN

## 📱 1. Activar WhatsApp Sandbox (IMPORTANTE)

### Desde tu teléfono:
1. **Abre WhatsApp**
2. **Envía mensaje a**: `+1 415 523 8886`
3. **Mensaje**: `join bar-weak`
4. **Espera confirmación** de Twilio

## 🔧 2. Configurar Credenciales

### Crear archivo .env:
```bash
copy .env.example .env
```

### Editar .env con tus datos reales:
```env
TWILIO_ACCOUNT_SID=tu_account_sid_de_twilio
TWILIO_AUTH_TOKEN=tu_auth_token_de_twilio
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

## 🏃‍♂️ 3. Ejecutar el Microservicio

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar servidor
python run.py
```

## 🧪 4. Probar WhatsApp

```bash
# Ejecutar test interactivo
python test_api.py
```

## 🔌 5. Integrar con Spring Boot

Copia el archivo `examples/AlertMicroserviceClient.java` a tu proyecto y úsalo así:

```java
@Autowired
private AlertMicroserviceClient alertClient;

// Enviar alerta
alertClient.sendStockAlert(
    "+TU_NUMERO",           // Tu número de WhatsApp
    "email@empresa.com",    // Email opcional
    "WHATSAPP",            // Canal
    "PROD001",             // ID producto
    "Producto X",          // Nombre
    5,                     // Stock actual
    20,                    // Stock mínimo  
    "Proveedor"            // Proveedor
);
```

---

**¡Ya estás listo para recibir alertas por WhatsApp!** 🎉

📖 Para más detalles ver: `TWILIO_SETUP.md` y `README.md`