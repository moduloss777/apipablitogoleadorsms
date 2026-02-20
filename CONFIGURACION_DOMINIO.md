# 🌐 Guía Completa: Configuración de Dominio

## 🎯 Objetivo

Configurar tu dominio personalizado (ej: `paga.me`) para que apunte a tu acortador de URLs en Render.

---

## 📋 Pasos Completos

### **Paso 1: Comprar Dominio**

#### Proveedores Recomendados:

**1. Namecheap** (Recomendado - Económico)
- Precio: $8-15 USD/año
- Sitio: https://www.namecheap.com
- Interfaz fácil de usar
- DNS rápido

**2. GoDaddy** (Popular)
- Precio: $10-20 USD/año
- Sitio: https://www.godaddy.com
- Soporte 24/7
- Muchas opciones

**3. Google Domains**
- Precio: $12-15 USD/año
- Sitio: https://domains.google
- Integración con Google
- Privacidad incluida

#### Sugerencias de Nombres:

✅ **Dominios Cortos (Mejores para SMS):**
- `paga.me` (ocupado)
- `link.co` (ocupado)
- `go.click`
- `pagos.app`
- `paga.link`
- `click.to`

✅ **Alternativas con tu marca:**
- `tupago.com`
- `linkpay.co`
- `mipago.link`

---

### **Paso 2: Deploy del Acortador en Render**

#### 2.1 Subir código a GitHub

```bash
cd shortener
git init
git add .
git commit -m "Acortador de URLs dinámico"
git remote add origin https://github.com/TU-USUARIO/url-shortener.git
git push -u origin main
```

#### 2.2 Conectar con Render

1. Ir a https://render.com
2. Click en "New +" → "Web Service"
3. Connect GitHub repository
4. Seleccionar `url-shortener`
5. Render detectará `render.yaml` automáticamente
6. Click "Create Web Service"

#### 2.3 Esperar deployment

```
⏳ Building...
⏳ Deploying...
✅ Live at: https://tu-app.onrender.com
```

**Probar:** Abre `https://tu-app.onrender.com` - debe mostrar el panel

---

### **Paso 3: Configurar DNS**

Depende de dónde compraste el dominio:

---

## 🔧 Configuración por Proveedor

### **A. Namecheap** (Más común)

#### 3.1 Ir a Advanced DNS

1. Login en Namecheap
2. Dashboard → Domain List
3. Click "Manage" en tu dominio
4. Tab "Advanced DNS"

#### 3.2 Agregar Records

**Opción 1: CNAME (Recomendado)**

```
Type: CNAME Record
Host: @
Value: tu-app.onrender.com
TTL: Automatic
```

```
Type: CNAME Record
Host: www
Value: tu-app.onrender.com
TTL: Automatic
```

**Opción 2: A Record**

Primero, obtener IP de Render:
```bash
ping tu-app.onrender.com
# Resultado: 216.24.57.1 (ejemplo)
```

Luego agregar:
```
Type: A Record
Host: @
Value: 216.24.57.1
TTL: Automatic
```

```
Type: A Record
Host: www
Value: 216.24.57.1
TTL: Automatic
```

#### 3.3 Eliminar registros antiguos

- Eliminar cualquier A Record o CNAME existente con Host "@" o "www"
- Dejar solo los que acabas de crear

---

### **B. GoDaddy**

#### 3.1 Ir a DNS Management

1. Login en GoDaddy
2. My Products → Domains
3. Click en tu dominio
4. Click "Manage DNS"

#### 3.2 Editar Records

**CNAME:**
```
Type: CNAME
Name: @
Value: tu-app.onrender.com
TTL: 600 seconds
```

**Para www:**
```
Type: CNAME
Name: www
Value: tu-app.onrender.com
TTL: 600 seconds
```

---

### **C. Google Domains**

#### 3.1 Ir a DNS

1. Login en Google Domains
2. My domains
3. Click en tu dominio
4. Menu lateral → DNS

#### 3.2 Custom records

```
Name: @
Type: CNAME
TTL: 1H
Data: tu-app.onrender.com
```

```
Name: www
Type: CNAME
TTL: 1H
Data: tu-app.onrender.com
```

---

### **Paso 4: Configurar Custom Domain en Render**

#### 4.1 Agregar dominio

1. Ve a tu servicio en Render
2. Settings → Custom Domains
3. Click "Add Custom Domain"
4. Ingresa: `tudominio.com`
5. Click "Save"

#### 4.2 Agregar www

1. Click "Add Custom Domain" nuevamente
2. Ingresa: `www.tudominio.com`
3. Click "Save"

#### 4.3 Verificación

Render te mostrará:
```
✓ tudominio.com - Verified
✓ www.tudominio.com - Verified
```

Si dice "Pending":
- Espera 5-10 minutos
- Verifica que DNS esté configurado correctamente
- Click "Refresh" en Render

---

### **Paso 5: SSL (HTTPS) Automático**

#### 5.1 Activación

Render activa SSL automáticamente:
```
⏳ Provisioning SSL certificate...
✅ SSL certificate active
```

Esto tarda 5-15 minutos.

#### 5.2 Verificar

```bash
# Debe redirigir a https:// automáticamente
curl -I http://tudominio.com

# Debe responder con 200
curl -I https://tudominio.com
```

---

### **Paso 6: Actualizar Variables de Entorno**

#### 6.1 En Render (Acortador)

1. Settings → Environment
2. Edit
3. Actualizar:
```
DOMINIO = tudominio.com
```
4. Save Changes
5. Deploy latest commit

#### 6.2 En Render (SMS Marketing)

1. Settings → Environment
2. Edit
3. Agregar:
```
URL_ACORTADOR = https://tudominio.com
```
4. Save Changes
5. Deploy latest commit

---

### **Paso 7: Verificación Final**

#### 7.1 Probar dominio directo

```bash
# Debe mostrar el panel del acortador
https://tudominio.com
```

#### 7.2 Crear campaña de prueba

```
Nombre: Test
URL Destino: https://google.com
Rotar cada: 5
Cantidad: 3

[Crear]
```

#### 7.3 Probar URL corta

Panel te muestra URLs generadas:
```
tudominio.com/a1b2c
tudominio.com/x9y8z
tudominio.com/m5n6p
```

Abre `https://tudominio.com/a1b2c` en el navegador:
- Debe redirigir a Google
- Dashboard debe incrementar clicks

---

## 🔍 Troubleshooting

### ❌ "DNS_PROBE_FINISHED_NXDOMAIN"

**Causa:** DNS no configurado o no propagado

**Solución:**
1. Verificar records en proveedor de dominio
2. Esperar 24-48 horas (propagación DNS)
3. Limpiar caché DNS:
```bash
# Windows
ipconfig /flushdns

# Mac
sudo dscacheutil -flushcache

# Linux
sudo systemd-resolve --flush-caches
```

### ❌ "SSL certificate pending"

**Causa:** DNS no verificado aún

**Solución:**
1. Esperar 15-30 minutos
2. Verificar que DNS apunte correctamente
3. Click "Refresh" en Render

### ❌ "This site can't be reached"

**Causa:** Dominio no apunta a Render

**Solución:**
1. Verificar CNAME o A Record
2. Usar herramienta: https://dnschecker.org
3. Ingresar tu dominio y verificar que apunte a Render

### ❌ URLs cortas no funcionan

**Causa:** Variable DOMINIO incorrecta

**Solución:**
1. Render → Environment
2. Verificar: `DOMINIO = tudominio.com` (sin https://)
3. Deploy latest commit

---

## 📊 Herramientas Útiles

### Verificar DNS
```
https://dnschecker.org
→ Ingresa: tudominio.com
→ Tipo: CNAME
→ Debe mostrar: tu-app.onrender.com
```

### Verificar SSL
```
https://www.ssllabs.com/ssltest/
→ Ingresa: tudominio.com
→ Debe dar: A o A+
```

### Ping
```bash
ping tudominio.com
# Debe responder con IP de Render
```

### Dig (DNS lookup)
```bash
dig tudominio.com
# Debe mostrar CNAME o A Record correcto
```

---

## 💡 Consejos

### 1. Usa CNAME en vez de A Record
- Más flexible
- No necesitas actualizar si Render cambia IP
- Recomendado por Render

### 2. Configura tanto @ como www
- `tudominio.com` → CNAME a Render
- `www.tudominio.com` → CNAME a Render

### 3. TTL bajo al inicio
- Usa TTL de 300-600 segundos al configurar
- Una vez funcione, puedes aumentar a 3600

### 4. Propagación DNS
- Puede tardar hasta 48 horas
- Generalmente 1-2 horas es suficiente
- No te desesperes si no funciona inmediatamente

### 5. Backup del dominio antiguo
- Guarda configuración DNS anterior
- Por si necesitas volver atrás

---

## ✅ Checklist Final

- [ ] ✅ Dominio comprado
- [ ] ✅ Acortador desplegado en Render
- [ ] ✅ DNS configurado (CNAME o A Record)
- [ ] ✅ Custom Domain agregado en Render
- [ ] ✅ SSL activo (https://)
- [ ] ✅ Variable DOMINIO actualizada
- [ ] ✅ Panel accesible: https://tudominio.com
- [ ] ✅ URL corta funciona y redirige
- [ ] ✅ Dashboard registra clicks
- [ ] ✅ SMS Marketing actualizado con URL_ACORTADOR

---

## 🎉 ¡Listo!

Tu acortador está funcionando en:
```
https://tudominio.com
```

URLs cortas generadas:
```
https://tudominio.com/a1b2c → Redirige a destino
https://tudominio.com/x9y8z → Redirige a destino
https://tudominio.com/m5n6p → Redirige a destino
```

---

## 📞 Siguiente Paso

Ahora integra con tu SMS Marketing siguiendo:
→ **INTEGRACION_SMS.md**
