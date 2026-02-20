# 🔗 Acortador Dinámico de URLs

Sistema inteligente de rotación automática de enlaces para SMS Marketing.

## 🎯 ¿Qué hace esta aplicación?

Crea **campañas de URLs cortas** que rotan automáticamente:

```
Mensaje 1-15:   "Paga en: tudominio.com/a1b2c"  → Redirige a: bit.ly/pago123
Mensaje 16-30:  "Paga en: tudominio.com/x9y8z"  → Redirige a: bit.ly/pago123
Mensaje 31-45:  "Paga en: tudominio.com/m5n6p"  → Redirige a: bit.ly/pago123
```

**Mismo destino, diferentes URLs cortas que cambian automáticamente** ✅

---

## ✨ Características Principales

### 🔄 Rotación Automática
- Define cuántos mensajes usa cada URL antes de rotar
- Genera múltiples variantes automáticamente
- Control total del ciclo de vida de cada link

### 📊 Panel de Control
- Interfaz web moderna y fácil de usar
- Dashboard con estadísticas en tiempo real
- Gestión completa de campañas

### 🔌 API REST
- Integración fácil con tu SMS Marketing
- Endpoint para obtener link dinámico actual
- Registro automático de usos

### 📈 Estadísticas
- Total de campañas activas
- URLs generadas
- Mensajes enviados
- Clicks registrados

---

## 🚀 Instalación

### Opción 1: Local (Desarrollo)

```bash
# 1. Clona el repositorio
git clone tu-repositorio.git
cd url-shortener

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Ejecuta la aplicación
python app.py

# 4. Abre en el navegador
http://localhost:5001
```

### Opción 2: Render (Producción)

1. Sube el código a GitHub
2. Conecta Render con tu repositorio
3. Render detectará automáticamente `render.yaml`
4. Click en "Deploy"

---

## 📋 Uso del Sistema

### 1️⃣ Crear Campaña

**En el panel web:**

```
Nombre: Pagos Davivienda
URL Destino: https://bit.ly/pago123
Rotar cada: 15 mensajes
Cantidad de URLs: 10
```

**Resultado:**
- Se generan 10 URLs cortas diferentes
- Cada una se usa en 15 mensajes
- Total: 150 mensajes antes de completar el ciclo

### 2️⃣ Obtener Link Dinámico (Desde SMS App)

**Endpoint API:**
```
GET /api/link-dinamico/{campana_id}
```

**Respuesta:**
```json
{
  "status": "ok",
  "url_corta": "https://tudominio.com/a1b2c",
  "codigo": "a1b2c",
  "usos": 5,
  "max_usos": 15
}
```

### 3️⃣ Redireccionamiento Automático

Cuando alguien abre `tudominio.com/a1b2c`:
1. Sistema registra el click
2. Incrementa contador de usos
3. Redirige a la URL destino
4. Actualiza estadísticas

---

## 🔌 Integración con SMS Marketing

### En tu aplicación de SMS, agrega:

```python
import requests

def obtener_link_dinamico(campana_id):
    """Obtener link actual de la campaña"""
    response = requests.get(f'https://tu-acortador.com/api/link-dinamico/{campana_id}')
    data = response.json()
    return data['url_corta']

# En el envío de SMS
def enviar_sms_con_link(numero, mensaje, campana_id):
    link = obtener_link_dinamico(campana_id)
    mensaje_final = mensaje.replace('{link}', link)
    # ... enviar SMS ...
```

---

## 📊 API Endpoints

### **GET** `/api/campanas`
Obtener todas las campañas

**Response:**
```json
[
  {
    "id": 1,
    "nombre": "Pagos Davivienda",
    "url_destino": "https://bit.ly/pago123",
    "rotar_cada": 15,
    "cantidad_urls": 10,
    "total_urls": 10,
    "total_usos": 45
  }
]
```

### **POST** `/api/campanas`
Crear nueva campaña

**Request:**
```json
{
  "nombre": "Pagos Davivienda",
  "url_destino": "https://bit.ly/pago123",
  "rotar_cada": 15,
  "cantidad_urls": 10
}
```

**Response:**
```json
{
  "status": "ok",
  "campana_id": 1,
  "urls_generadas": ["a1b2c", "x9y8z", "m5n6p", ...]
}
```

### **GET** `/api/campanas/{id}/urls`
Obtener URLs de una campaña

**Response:**
```json
[
  {
    "id": 1,
    "codigo": "a1b2c",
    "usos": 15,
    "max_usos": 15,
    "clicks": 12,
    "activa": 1
  }
]
```

### **GET** `/api/link-dinamico/{campana_id}`
Obtener link dinámico actual

**Response:**
```json
{
  "status": "ok",
  "url_corta": "https://tudominio.com/a1b2c",
  "codigo": "a1b2c",
  "usos": 5,
  "max_usos": 15
}
```

### **POST** `/api/registrar-uso/{codigo}`
Registrar uso manual de una URL

**Response:**
```json
{
  "status": "ok"
}
```

### **DELETE** `/api/campanas/{id}`
Eliminar campaña y sus URLs

**Response:**
```json
{
  "status": "ok"
}
```

### **GET** `/api/stats`
Obtener estadísticas globales

**Response:**
```json
{
  "total_campanas": 5,
  "total_urls": 50,
  "total_usos": 234,
  "total_clicks": 189
}
```

---

## ⚙️ Configuración del Dominio

### Paso 1: Comprar Dominio

Recomendaciones de dominios cortos:
- **Namecheap** (económico)
- **GoDaddy** (popular)
- **Google Domains** (confiable)

Ejemplos de nombres:
- `paga.me`
- `link.co`
- `go.click`
- `click.to`

### Paso 2: Configurar DNS

En tu proveedor de dominio (ej: Namecheap):

**Tipo A Record:**
```
Host: @
Value: [IP de Render]
TTL: Automatic
```

**CNAME (alternativa):**
```
Host: @
Value: tu-app.onrender.com
TTL: Automatic
```

### Paso 3: Configurar en Render

1. Ve a tu servicio en Render
2. Settings → Custom Domains
3. Click "Add Custom Domain"
4. Ingresa: `tudominio.com`
5. Render te dará instrucciones DNS específicas

### Paso 4: Actualizar Variable de Entorno

En Render:
```
DOMINIO = tudominio.com
```

### Paso 5: SSL Automático

Render configura SSL (https://) automáticamente.
Espera 5-10 minutos para que se active.

---

## 🗃️ Base de Datos

### Estructura

**Tabla: campanas**
```sql
id              INTEGER PRIMARY KEY
nombre          TEXT
url_destino     TEXT
rotar_cada      INTEGER (cada cuántos mensajes rotar)
cantidad_urls   INTEGER (total de URLs generadas)
activa          INTEGER (1 = activa, 0 = pausada)
creada_en       TIMESTAMP
```

**Tabla: urls**
```sql
id              INTEGER PRIMARY KEY
campana_id      INTEGER (FK a campanas)
codigo          TEXT UNIQUE (código corto, ej: "a1b2c")
usos            INTEGER (veces usada)
max_usos        INTEGER (máximo de usos permitidos)
activa          INTEGER
creada_en       TIMESTAMP
```

**Tabla: clicks**
```sql
id              INTEGER PRIMARY KEY
url_id          INTEGER (FK a urls)
ip              TEXT
user_agent      TEXT
fecha           TIMESTAMP
```

---

## 📖 Ejemplos de Uso

### Ejemplo 1: Campaña Básica

```python
# Crear campaña para 100 mensajes
POST /api/campanas
{
  "nombre": "Promo Navidad",
  "url_destino": "https://mitienda.com/promo",
  "rotar_cada": 20,
  "cantidad_urls": 5
}

# Resultado:
# - 5 URLs cortas
# - Cada una para 20 mensajes
# - Total: 100 mensajes
```

### Ejemplo 2: Integración en SMS

```python
# En tu app de SMS Marketing

campana_id = 1  # ID de tu campaña

for numero in lista_numeros:
    # Obtener link dinámico
    link = obtener_link_dinamico(campana_id)
    
    # Crear mensaje
    mensaje = f"Paga tu saldo en: {link}"
    
    # Enviar SMS
    enviar_sms(numero, mensaje)
```

### Ejemplo 3: Múltiples Campañas

```python
# Campaña A: Pagos
campana_pagos = 1
link_pagos = obtener_link_dinamico(campana_pagos)

# Campaña B: Promociones
campana_promos = 2
link_promos = obtener_link_dinamico(campana_promos)

# Usar según tipo de mensaje
if tipo == "pago":
    link = link_pagos
else:
    link = link_promos
```

---

## 🔒 Seguridad

### Base de Datos
- SQLite para desarrollo
- Persistente en Render (storage automático)
- Backup recomendado para producción

### Códigos únicos
- Generación aleatoria
- Verificación de duplicados
- Longitud configurable (default: 6 caracteres)

### Rate limiting
- Recomendado agregar en producción
- Limitar consultas por IP
- Prevenir abuso del sistema

---

## 📈 Monitoreo

### Dashboard en tiempo real
- Actualización automática cada 10 segundos
- Estadísticas de uso
- Estado de cada campaña

### Logs en Render
```bash
# Ver logs en vivo
✓ Redirigiendo: a1b2c → https://bit.ly/pago123
✓ Click registrado desde: 192.168.1.1
✓ Contador actualizado: 15/15 (URL completa)
```

---

## 🐛 Solución de Problemas

### Error: "No hay URLs disponibles"
**Causa:** Todas las URLs de la campaña están llenas
**Solución:** Crear nueva campaña o agregar más URLs

### Error: "Link no encontrado (404)"
**Causa:** Código incorrecto o URL desactivada
**Solución:** Verificar que el código existe en el panel

### Dominio no funciona
**Causa:** DNS no propagado
**Solución:** Esperar 24-48 horas para propagación completa

---

## 📝 Roadmap Futuro

- [ ] Autenticación de usuarios
- [ ] PostgreSQL para producción
- [ ] Analytics avanzados (geolocalización, dispositivos)
- [ ] Webhooks para notificaciones
- [ ] Límites de tiempo (expirar URLs)
- [ ] QR codes automáticos
- [ ] Estadísticas por campaña (CTR, conversión)

---

## 📄 Licencia

Uso libre para fines comerciales y personales.

---

## 🤝 Soporte

Para problemas o dudas:
1. Revisa esta documentación
2. Verifica logs en Render
3. Prueba con Postman/curl los endpoints
4. Confirma configuración de DNS

---

## ✅ Checklist de Implementación

### Backend
- [x] Sistema de rotación automática
- [x] Base de datos SQLite
- [x] API REST completa
- [x] Registro de clicks
- [x] Estadísticas en tiempo real

### Frontend
- [x] Panel web moderno
- [x] Dashboard con stats
- [x] Gestión de campañas
- [x] Vista de URLs por campaña
- [x] Responsive design

### Deploy
- [x] Configuración para Render
- [x] Health check endpoint
- [x] Variables de entorno
- [x] SSL automático

### Documentación
- [x] README completo
- [x] Ejemplos de uso
- [x] Guía de configuración DNS
- [x] API documentation

---

¡Listo para usar! 🚀
