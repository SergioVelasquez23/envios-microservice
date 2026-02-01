# 📱 Configuración de Twilio WhatsApp Sandbox

Esta guía te ayudará a configurar el sandbox de WhatsApp de Twilio para enviar mensajes.

## 🔧 Configuración Inicial

### 1. Datos de Twilio que tienes:
- **Número WhatsApp**: `+14155238886`
- **Código de activación**: `join bar-weak`

### 2. Activar tu número en el Sandbox

**PASO CRÍTICO**: Antes de usar el microservicio, debes activar tu número personal de WhatsApp en el sandbox:

1. **Abre WhatsApp** en tu teléfono
2. **Envía un mensaje** al número: `+1 415 523 8886`
3. **El mensaje debe ser exactamente**: `join bar-weak`
4. **Espera la confirmación** de Twilio (recibirás un mensaje de confirmación)

### 3. Configurar el archivo .env

```env
# Twilio WhatsApp Sandbox
TWILIO_ACCOUNT_SID=tu_account_sid_real
TWILIO_AUTH_TOKEN=tu_auth_token_real  
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

## ✅ Verificación de Configuración

### Probar desde el Dashboard de Twilio:
1. Ir a **Twilio Console** > **Messaging** > **Try it out** > **Send a WhatsApp message**
2. Verificar que tu número aparezca en la lista de números autorizados
3. Enviar un mensaje de prueba

### Probar desde el Microservicio:
```bash
# Ejecutar el microservicio
python run.py

# En otra terminal, probar con curl:
curl -X POST http://localhost:5000/api/alerts/send \
  -H "Content-Type: application/json" \
  -d '{
    "tipo_alerta": "STOCK",
    "destinatario_whatsapp": "+TU_NUMERO_COMPLETO",
    "canal": "WHATSAPP",
    "datos": {
      "producto_id": "TEST001",
      "nombre_producto": "Producto de Prueba",
      "stock_actual": 5,
      "stock_minimo": 20,
      "proveedor": "Proveedor Test"
    }
  }'
```

## 📝 Notas Importantes

### Formato de Números:
- ✅ **Correcto**: `+5491234567890` (con código de país)
- ❌ **Incorrecto**: `91234567890` (sin código de país)
- ❌ **Incorrecto**: `+549-11-2345-6789` (con guiones)

### Limitaciones del Sandbox:
- Solo puedes enviar a números **previamente autorizados**
- Cada número debe enviar `join bar-weak` para autorizarse
- Máximo 5-10 números en el sandbox gratuito
- Los mensajes incluirán un prefijo indicando que es sandbox

### Para Producción:
- Solicitar **número de WhatsApp Business oficial**
- Completar el proceso de verificación de Facebook/Meta
- Actualizar `TWILIO_WHATSAPP_NUMBER` al nuevo número

## 🐛 Solución de Problemas

### Error: "Unverified Contact"
- **Causa**: El número destinatario no está autorizado en el sandbox
- **Solución**: El destinatario debe enviar `join bar-weak` a `+14155238886`

### Error: "Invalid WhatsApp Number"  
- **Causa**: Formato de número incorrecto
- **Solución**: Usar formato internacional completo: `+5491234567890`

### Error: "Authentication failed"
- **Causa**: ACCOUNT_SID o AUTH_TOKEN incorrectos
- **Solución**: Verificar credenciales en Twilio Console

## 🧪 Script de Prueba Rápida

```python
# test_whatsapp.py
import requests

def test_whatsapp():
    data = {
        "tipo_alerta": "STOCK",
        "destinatario_whatsapp": "+TU_NUMERO_AQUI",  # Cambiar por tu número
        "canal": "WHATSAPP",
        "datos": {
            "producto_id": "TEST001",
            "nombre_producto": "Producto de Prueba",
            "stock_actual": 5,
            "stock_minimo": 20,
            "proveedor": "Proveedor Test"
        }
    }
    
    response = requests.post(
        "http://localhost:5000/api/alerts/send",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

if __name__ == "__main__":
    test_whatsapp()
```

## 🔗 Enlaces Útiles

- **Twilio Console**: https://console.twilio.com/
- **WhatsApp Sandbox**: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
- **Documentación**: https://www.twilio.com/docs/whatsapp/sandbox

---

**¡Tu configuración está lista!** Solo falta activar tu número enviando el código y agregar tus credenciales reales al archivo `.env` 🚀