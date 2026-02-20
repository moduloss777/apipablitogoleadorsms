# 🚀 GUÍA DE INSTALACIÓN COMPLETA - PASO A PASO

## ✅ CHECKLIST COMPLETO

### **Antes de empezar, necesitas:**
- [ ] Cuenta en GitHub (gratis)
- [ ] Cuenta en Render (gratis)
- [ ] Git instalado en tu computadora
- [ ] Dominio comprado (opcional para empezar)

---

## 📦 PASO 1: PREPARAR ARCHIVOS

### 1.1 Descargar archivos del acortador

Ya tienes la carpeta `shortener/` con todos estos archivos:

```
shortener/
├── app.py                      ✅ Backend
├── templates/
│   ├── index.html             ✅ Panel web
│   └── 404.html               ✅ Página error
├── requirements.txt           ✅ Dependencias
├── render.yaml                ✅ Config Render
├── Procfile                   ✅ Comando inicio
├── runtime.txt                ✅ Python version
├── .gitignore                 ✅ Archivos a ignorar
├── README.md                  ✅ Documentación
├── INTEGRACION_SMS.md         ✅ Guía integración
└── CONFIGURACION_DOMINIO.md   ✅ Guía dominio
```

### 1.2 Verificar que todo esté completo

```bash
# Abre la carpeta shortener
cd shortener

# Lista archivos
ls -la

# Debes ver TODOS los archivos de arriba
```

---

## 🐙 PASO 2: SUBIR A GITHUB

### 2.1 Crear repositorio en GitHub

1. Ve a https://github.com
2. Login o crea cuenta
3. Click en "New" (botón verde arriba derecha)
4. Nombre del repo: `url-shortener`
5. Descripción: `Acortador dinámico de URLs para SMS Marketing`
6. **Público o Privado:** (elige el que prefieras)
7. **NO marcar** "Add README"
8. Click en "Create repository"

### 2.2 Subir código

En tu terminal (en la carpeta `shortener`):

```bash
# Paso 1: Inicializar git
git init

# Paso 2: Agregar todos los archivos
git add .

# Paso 3: Hacer commit
git commit -m "Acortador dinámico de URLs v1.0"

# Paso 4: Conectar con GitHub (REEMPLAZA TU-USUARIO)
git remote add origin https://github.com/TU-USUARIO/url-shortener.git

# Paso 5: Subir a GitHub
git push -u origin main
```

**Si da error de "main" vs "master":**
```bash
git branch -M main
git push -u origin main
```

### 2.3 Verificar en GitHub

Refresca la página de GitHub:
- Debes ver todos los archivos
- README.md debe mostrarse abajo
- ✅ Listo para conectar con Render

---

## 🌐 PASO 3: DEPLOY EN RENDER

### 3.1 Crear cuenta en Render

1. Ve a https://render.com
2. Click en "Get Started"
3. Elige "Sign up with GitHub"
4. Autoriza Render

### 3.2 Crear Web Service

1. Dashboard de Render
2. Click en "New +"
3. Selecciona "Web Service"
4. Click en "Connect a repository"
5. Busca `url-shortener`
6. Click en "Connect"

### 3.3 Configuración del servicio

Render auto-detecta `render.yaml`, pero verifica:

```
Name: url-shortener (o el que quieras)
Region: Oregon (US West)
Branch: main
Build Command: pip install --upgrade pip && pip install -r requirements.txt
Start Command: gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120
Plan: Free
```

### 3.4 Variables de entorno

En la sección "Environment":

```
PYTHON_VERSION = 3.11.7
DOMINIO = localhost:5000
```

**Nota:** Cambiarás `DOMINIO` después cuando tengas tu dominio real.

### 3.5 Deploy

1. Click en "Create Web Service"
2. Render empezará a construir:

```
⏳ Building...
   → Installing Python 3.11.7
   → Installing dependencies
   → Starting application

⏳ Deploying...

✅ Live!
```

Esto tarda 3-5 minutos.

### 3.6 Verificar que funciona

Render te dará una URL:
```
https://url-shortener-xxxx.onrender.com
```

**Abre esa URL en el navegador:**
- Debes ver el panel del acortador
- Dashboard con estadísticas en 0
- Formulario para crear campañas
- ✅ Si lo ves, ¡funciona!

---

## 🧪 PASO 4: PRUEBA INICIAL (Sin dominio)

### 4.1 Crear campaña de prueba

En el panel web que acabas de abrir:

```
Nombre: Test
URL Destino: https://google.com
Rotar cada: 5
Cantidad de URLs: 3

[Crear Campaña]
```

Debe decir:
```
✅ Campaña creada exitosamente
3 URLs generadas
```

### 4.2 Ver URLs generadas

1. En la sección "Campañas Activas"
2. Click en "Ver URLs"
3. Verás algo como:

```
https://url-shortener-xxxx.onrender.com/a1b2c
https://url-shortener-xxxx.onrender.com/x9y8z
https://url-shortener-xxxx.onrender.com/m5n6p
```

### 4.3 Probar redirección

1. Copia la primera URL
2. Ábrela en una nueva pestaña
3. Debe redirigir a Google
4. Vuelve al panel
5. En "Campañas Activas" → "Ver URLs"
6. Debe mostrar: `Usos: 1/5` y `Clicks: 1`

✅ **¡Si todo esto funciona, tu acortador está operativo!**

---

## 🌍 PASO 5: COMPRAR Y CONFIGURAR DOMINIO (Opcional pero recomendado)

### 5.1 Comprar dominio

**Proveedores recomendados:**

**Namecheap** (más fácil):
1. Ve a https://www.namecheap.com
2. Busca un dominio corto
3. Ejemplos: `paga.link`, `mipago.co`, `link.to`
4. Agrega al carrito
5. Paga (~$10-15 USD/año)

**Sugerencias de nombres:**
- `tupago.link`
- `linkpay.co`
- `paga.click`
- `sms.link`
- `rapido.link`

### 5.2 Configurar DNS en Namecheap

1. Login en Namecheap
2. Dashboard → Domain List
3. Click "Manage" en tu dominio
4. Tab "Advanced DNS"
5. Eliminar todos los records existentes
6. Agregar NUEVO record:

```
Type: CNAME Record
Host: @
Value: url-shortener-xxxx.onrender.com
TTL: Automatic
```

```
Type: CNAME Record
Host: www
Value: url-shortener-xxxx.onrender.com
TTL: Automatic
```

**IMPORTANTE:** Reemplaza `url-shortener-xxxx.onrender.com` con TU URL de Render.

7. Click "Save All Changes"

### 5.3 Configurar dominio en Render

1. Ve a tu servicio en Render
2. Click en "Settings"
3. Scroll hasta "Custom Domains"
4. Click "Add Custom Domain"
5. Escribe: `tudominio.com` (sin https://)
6. Click "Save"

Render dirá:
```
⏳ Verifying DNS configuration...
```

Espera 5-10 minutos, luego:
```
✅ tudominio.com - Verified
```

### 5.4 Activar SSL (HTTPS)

Render lo hace automáticamente:
```
⏳ Provisioning SSL certificate...
⏰ Wait 5-15 minutes...
✅ SSL certificate active
```

### 5.5 Actualizar variable DOMINIO

1. Render → Settings → Environment
2. Edit
3. Cambiar:
```
DOMINIO = tudominio.com
```
4. Save Changes
5. Render hará redeploy automático

### 5.6 Verificar dominio

Espera 1-2 horas (propagación DNS), luego:

```
https://tudominio.com → Debe mostrar el panel
https://tudominio.com/a1b2c → Debe redirigir
```

---

## 🔗 PASO 6: INTEGRACIÓN CON SMS MARKETING

### 6.1 Actualizar SMS Marketing en Render

1. Ve a tu servicio de SMS Marketing en Render
2. Settings → Environment
3. Add Environment Variable:

```
URL_ACORTADOR = https://tudominio.com
```

(Si no tienes dominio aún, usa la URL de Render)

4. Save

### 6.2 Modificar código SMS (ver INTEGRACION_SMS.md)

Seguir la guía completa en `INTEGRACION_SMS.md` para:
- Agregar función `obtener_link_dinamico()`
- Modificar `reemplazar_variables()`
- Agregar variable `{link}` en mensajes

### 6.3 Deploy SMS Marketing actualizado

```bash
cd ../sms-marketing  # O tu carpeta de SMS
git add .
git commit -m "Integración con acortador de URLs"
git push origin main
```

Render detectará el push y hará redeploy automático.

---

## 🎉 PASO 7: PRUEBA COMPLETA DEL SISTEMA

### 7.1 En el acortador

1. Abre `https://tudominio.com`
2. Crear nueva campaña:
```
Nombre: Pagos Prueba
URL Destino: https://bit.ly/tu-link-real
Rotar cada: 15
Cantidad: 5
```

### 7.2 En SMS Marketing

1. Abre tu panel de SMS
2. Sube archivo CSV con 30 números
3. Mensaje:
```
Davivienda te notifica; transaccion realizada por {monto}, 
si no reconoces cancela: {link}
```
4. Selecciona campaña: "Pagos Prueba"
5. Enviar

### 7.3 Verificar rotación

En el dashboard del acortador:
- Mensajes 1-15: URL #1
- Mensajes 16-30: URL #2

En "Ver URLs" de la campaña:
```
tudominio.com/abc123 - 15/15 usos ✅
tudominio.com/xyz789 - 15/15 usos ✅
```

✅ **¡Sistema completo funcionando!**

---

## 📊 ESTRUCTURA FINAL

```
GitHub:
├── url-shortener (repo 1)
│   └── (acortador de URLs)
└── sms-marketing (repo 2)
    └── (sistema de SMS)

Render:
├── url-shortener (servicio 1)
│   └── https://tudominio.com
└── sms-marketing (servicio 2)
    └── https://sms-tudominio.onrender.com

Namecheap:
└── tudominio.com
    └── DNS → Render
```

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### ❌ Error al hacer git push

**Problema:** `fatal: repository not found`

**Solución:**
```bash
# Verificar URL del repositorio
git remote -v

# Si está mal, actualizar
git remote set-url origin https://github.com/TU-USUARIO/url-shortener.git

# Intentar de nuevo
git push -u origin main
```

### ❌ Render no encuentra render.yaml

**Problema:** Deploy falla o pide configuración manual

**Solución:**
1. Verificar que `render.yaml` esté en la raíz del repo
2. Verificar que el archivo esté bien formateado (YAML sensible a espacios)
3. Si falla, configurar manualmente en Render

### ❌ Panel no se ve (blank page)

**Problema:** Página en blanco al abrir URL de Render

**Solución:**
1. Render → Logs → Ver errores
2. Verificar que carpeta `templates/` exista
3. Verificar que `index.html` esté dentro de `templates/`

### ❌ URLs cortas no funcionan (404)

**Problema:** `tudominio.com/abc123` da error 404

**Solución:**
1. Verificar que la campaña esté activa
2. Verificar código en el panel "Ver URLs"
3. Verificar variable `DOMINIO` en Render

### ❌ DNS no propaga

**Problema:** Dominio no funciona después de configurar

**Solución:**
1. Esperar 24-48 horas (propagación DNS)
2. Verificar DNS: https://dnschecker.org
3. Verificar CNAME apunta a Render
4. Limpiar caché DNS:
```bash
# Windows
ipconfig /flushdns

# Mac
sudo dscacheutil -flushcache
```

---

## ✅ CHECKLIST FINAL

### Acortador:
- [ ] ✅ Repositorio en GitHub
- [ ] ✅ Deploy en Render exitoso
- [ ] ✅ Panel accesible en URL de Render
- [ ] ✅ Campaña de prueba creada
- [ ] ✅ URLs generadas
- [ ] ✅ Redirección funciona
- [ ] ✅ Clicks se registran

### Dominio (opcional):
- [ ] ✅ Dominio comprado
- [ ] ✅ DNS configurado (CNAME)
- [ ] ✅ Custom Domain en Render
- [ ] ✅ SSL activo (https://)
- [ ] ✅ Variable DOMINIO actualizada
- [ ] ✅ Panel accesible en tu dominio

### Integración SMS:
- [ ] ✅ Variable URL_ACORTADOR configurada
- [ ] ✅ Código SMS modificado
- [ ] ✅ Variable {link} funciona
- [ ] ✅ Rotación automática probada

---

## 🚀 SIGUIENTE NIVEL

Una vez todo funcione:

1. **Monitorear:** Dashboard de estadísticas
2. **Optimizar:** Ajustar "rotar cada" según resultados
3. **Escalar:** Crear múltiples campañas
4. **Analizar:** Ver qué URLs tienen más clicks

---

## 📞 AYUDA ADICIONAL

**Documentación completa:**
- `README.md` - Documentación principal
- `INTEGRACION_SMS.md` - Integrar con SMS
- `CONFIGURACION_DOMINIO.md` - Configurar dominio

**Logs en Render:**
```
Dashboard → Tu servicio → Logs
```

**Testing API:**
```bash
# Ver campañas
curl https://tudominio.com/api/campanas

# Ver estadísticas
curl https://tudominio.com/api/stats

# Obtener link dinámico
curl https://tudominio.com/api/link-dinamico/1
```

---

¡TODO LISTO PARA INSTALAR! 🎉

Tiempo estimado total:
- Subir a GitHub: 5 minutos
- Deploy en Render: 5 minutos
- Prueba inicial: 5 minutos
- Comprar dominio: 10 minutos (opcional)
- Configurar DNS: 5 minutos (opcional)
- Integrar SMS: 15 minutos

**Total: 30-45 minutos** (sin contar propagación DNS)
