# Instrucciones para subir a GitHub

## Pasos para crear el repositorio en GitHub:

1. **Ir a GitHub.com** y hacer login
2. **Crear nuevo repositorio:**
   - Clic en el botón "New" o "+"
   - Nombre del repositorio: `envios-microservice` 
   - Descripción: `Microservicio de alertas con WhatsApp y Email para integración con Spring Boot`
   - Mantenerlo **público** o **privado** según tu preferencia
   - **NO inicializar** con README, .gitignore o licencia (ya los tenemos)
3. **Copiar la URL del repositorio** que aparecerá después de crearlo

## Comandos para conectar y subir:

```bash
# Cambiar a la rama main (recomendado)
git branch -M main

# Agregar el repositorio remoto (reemplazar con tu URL)
git remote add origin https://github.com/TU_USUARIO/envios-microservice.git

# Subir el código
git push -u origin main
```

## Estructura del proyecto subido:

```
envios-microservice/
├── app/                    # Código del microservicio
├── examples/              # Ejemplos de integración
├── README.md             # Documentación completa
├── requirements.txt      # Dependencias Python
├── .env.example         # Ejemplo de configuración
├── .gitignore          # Archivos ignorados
└── TWILIO_SETUP.md    # Guía de configuración Twilio
```