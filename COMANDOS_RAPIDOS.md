# ⚡ COMANDOS RÁPIDOS - COPIAR Y PEGAR

## 🚀 INSTALACIÓN EXPRESS (15 MINUTOS)

### PASO 1: Subir a GitHub (5 min)

```bash
# Navega a la carpeta shortener
cd shortener

# Inicializar git
git init

# Agregar archivos
git add .

# Commit
git commit -m "Acortador dinámico de URLs v1.0"

# Conectar con GitHub (REEMPLAZA TU-USUARIO)
git remote add origin https://github.com/TU-USUARIO/url-shortener.git

# Subir
git push -u origin main
```

**Si da error "main" vs "master":**
```bash
git branch -M main
git push -u origin main
```

---

### PASO 2: Deploy en Render (Automático)

1. Ve a https://render.com
2. New + → Web Service
3. Connect GitHub → url-shortener
4. Render auto-detecta todo
5. Click "Create Web Service"
6. ¡Espera 3-5 minutos!

**URL resultante:**
```
https://url-shortener-xxxx.onrender.com
```

---

### PASO 3: Prueba Rápida (2 min)

```bash
# Obtener estadísticas
curl https://url-shortener-xxxx.onrender.com/api/stats

# Crear campaña de prueba
curl -X POST https://url-shortener-xxxx.onrender.com/api/campanas \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Test",
    "url_destino": "https://google.com",
    "rotar_cada": 5,
    "cantidad_urls": 3
  }'

# Obtener link dinámico
curl https://url-shortener-xxxx.onrender.com/api/link-dinamico/1
```

---

## 🌐 CONFIGURACIÓN DOMINIO (5 MIN + ESPERA)

### En Namecheap (después de comprar):

```
Advanced DNS → Add New Record:

Type: CNAME Record
Host: @
Value: url-shortener-xxxx.onrender.com
TTL: Automatic

Type: CNAME Record
Host: www
Value: url-shortener-xxxx.onrender.com
TTL: Automatic
```

### En Render:

```
Settings → Custom Domains → Add Custom Domain
→ tudominio.com
→ Save
```

### Actualizar variable:

```
Settings → Environment → Edit
DOMINIO = tudominio.com
→ Save Changes
```

---

## 🔗 INTEGRACIÓN SMS (10 MIN)

### Variables en Render (SMS Marketing):

```
Settings → Environment → Add
URL_ACORTADOR = https://tudominio.com
→ Save
```

### Código para agregar en app.py del SMS:

```python
# Al inicio (después de imports)
URL_ACORTADOR = os.environ.get('URL_ACORTADOR', 'http://localhost:5001')

def obtener_link_dinamico(campana_id=1):
    try:
        response = requests.get(f'{URL_ACORTADOR}/api/link-dinamico/{campana_id}', timeout=5)
        data = response.json()
        if data['status'] == 'ok':
            return data['url_corta']
    except:
        return None

# Modificar reemplazar_variables()
def reemplazar_variables(mensaje, row_data, link_dinamico=None):
    mensaje_final = mensaje
    for columna, valor in row_data.items():
        placeholder = "{" + columna + "}"
        if placeholder in mensaje_final:
            mensaje_final = mensaje_final.replace(placeholder, str(valor))
    
    # NUEVO: Reemplazar {link}
    if link_dinamico and '{link}' in mensaje_final:
        mensaje_final = mensaje_final.replace('{link}', link_dinamico)
    
    return mensaje_final
```

### Deploy actualizado:

```bash
cd ../sms-marketing
git add app.py
git commit -m "Integración acortador URLs"
git push origin main
```

---

## 🧪 TESTING COMPLETO

### Test 1: API del Acortador

```bash
# Ver campañas
curl https://tudominio.com/api/campanas

# Ver stats
curl https://tudominio.com/api/stats

# Crear campaña
curl -X POST https://tudominio.com/api/campanas \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Pagos Test",
    "url_destino": "https://bit.ly/pago123",
    "rotar_cada": 15,
    "cantidad_urls": 10
  }'

# Obtener link (reemplaza 1 con ID de tu campaña)
curl https://tudominio.com/api/link-dinamico/1
```

### Test 2: Redirección

```bash
# Abrir en navegador (reemplaza código)
https://tudominio.com/a1b2c

# Debe redirigir al destino
# Luego verificar en panel: Clicks debe incrementar
```

### Test 3: Integración SMS

```bash
# Archivo CSV de prueba
cat > test.csv << EOF
numero,monto
3001234567,19900
3109876543,25000
3201122334,18500
EOF

# Mensaje de prueba
"Davivienda te notifica; transaccion por {monto}, cancela: {link}"

# Enviar y verificar que {link} se reemplaza con URL del acortador
```

---

## 📊 VERIFICACIÓN RÁPIDA

### Checklist en 1 minuto:

```bash
# 1. Acortador responde
curl -I https://tudominio.com
# Debe dar: HTTP/2 200

# 2. API funciona
curl https://tudominio.com/api/stats | jq
# Debe mostrar JSON con stats

# 3. Base de datos funciona
curl https://tudominio.com/api/campanas | jq
# Debe mostrar array (vacío o con campañas)

# 4. Health check
curl https://tudominio.com/health
# Debe dar: {"status":"ok"}
```

---

## 🔧 COMANDOS ÚTILES

### Ver logs en vivo (Render):

```
Dashboard → Tu servicio → Logs → Ver en tiempo real
```

### Verificar DNS:

```bash
# Ver configuración DNS
nslookup tudominio.com

# Ver propagación global
# Abrir: https://dnschecker.org
# Ingresar: tudominio.com
# Tipo: CNAME
```

### Reiniciar servicio:

```
Render → Manual Deploy → Deploy latest commit
```

### Limpiar caché DNS local:

```bash
# Windows
ipconfig /flushdns

# Mac
sudo dscacheutil -flushcache
sudo killall -HUP mDNSResponder

# Linux
sudo systemd-resolve --flush-caches
```

---

## 🐛 TROUBLESHOOTING RÁPIDO

### Panel no carga:

```bash
# Ver logs
Render → Logs

# Buscar errores
# Si dice "No module named 'flask'"
# → Verificar requirements.txt

# Si dice "Address already in use"
# → Verificar startCommand en render.yaml
```

### URLs 404:

```bash
# Verificar campaña existe
curl https://tudominio.com/api/campanas

# Verificar código
curl https://tudominio.com/api/campanas/1/urls

# Verificar variable DOMINIO
Render → Settings → Environment → DOMINIO
```

### Dominio no funciona:

```bash
# Verificar DNS
nslookup tudominio.com
# Debe apuntar a Render

# Verificar Custom Domain
Render → Settings → Custom Domains
# Debe estar "Verified"

# Esperar propagación
# 1-2 horas normalmente
# Hasta 48 horas máximo
```

---

## 📱 PRUEBA CON SMS REAL

### Crear campaña real:

```bash
# En panel web:
Nombre: Pagos Reales
URL Destino: https://tu-link-de-pago-real.com
Rotar cada: 15
Cantidad: 20
```

### Archivo CSV:

```csv
numero,nombre,monto
3001234567,Cliente1,50000
3109876543,Cliente2,75000
```

### Mensaje SMS:

```
Hola {nombre}, tu saldo pendiente es ${monto}. 
Paga aquí: {link}
Válido hasta fin de mes.
```

### Resultado esperado:

```
SMS 1-15: "... Paga aquí: tudominio.com/abc123"
SMS 16-30: "... Paga aquí: tudominio.com/xyz789"
SMS 31-45: "... Paga aquí: tudominio.com/def456"
```

---

## 📈 MONITOREO

### Ver stats en tiempo real:

```bash
# Cada 5 segundos
watch -n 5 'curl -s https://tudominio.com/api/stats | jq'
```

### Dashboard web:

```
https://tudominio.com
→ Actualiza automáticamente cada 10 segundos
```

---

## 🎯 SIGUIENTES PASOS

```bash
# 1. Crear múltiples campañas para diferentes productos
# 2. Ajustar "rotar_cada" según tasa de clicks
# 3. Monitorear qué URLs tienen mejor conversión
# 4. Escalar agregando más URLs a campañas activas
# 5. Integrar con analytics (Google Analytics, etc.)
```

---

## ⚡ ONE-LINER COMPLETO

```bash
cd shortener && \
git init && \
git add . && \
git commit -m "Initial commit" && \
git remote add origin https://github.com/TU-USUARIO/url-shortener.git && \
git push -u origin main && \
echo "✅ Código subido! Ahora ve a Render y conecta el repo"
```

---

¡LISTO PARA USAR! 🚀
