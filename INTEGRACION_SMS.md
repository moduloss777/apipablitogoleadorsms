# 🔗 Guía de Integración: SMS Marketing + Acortador

## 📋 Pasos para Integrar Ambas Aplicaciones

### **Arquitectura Completa**

```
┌─────────────────────────────────────────────┐
│  Panel SMS Marketing                        │
│  (tudominio-sms.onrender.com)              │
│                                             │
│  Usuario sube archivo CSV                  │
│  Escribe mensaje con {link}                │
│  Sistema obtiene URLs del acortador        │
└─────────────────────────────────────────────┘
                    ↓
                    ↓ API Request
                    ↓
┌─────────────────────────────────────────────┐
│  Acortador de URLs                          │
│  (paga.me o tu-dominio.com)                │
│                                             │
│  Devuelve: paga.me/a1b2c                   │
│  Rotación automática cada 15 SMS           │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  SMS Enviado                                │
│  "Davivienda te notifica; paga en:         │
│   paga.me/a1b2c"                           │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  Usuario hace click                         │
│  paga.me/a1b2c                             │
│          ↓                                  │
│  Redirige a: bit.ly/pago123                │
└─────────────────────────────────────────────┘
```

---

## 🔧 Modificación del SMS Marketing (app.py)

### 1️⃣ Agregar imports y configuración

```python
# Al inicio de app.py (línea ~12)

# URL del acortador (cambiar cuando esté desplegado)
URL_ACORTADOR = os.environ.get('URL_ACORTADOR', 'http://localhost:5001')
CAMPANA_ID_DEFAULT = 1  # ID de campaña por defecto

def obtener_link_dinamico(campana_id=None):
    """Obtener link dinámico del acortador"""
    if campana_id is None:
        campana_id = CAMPANA_ID_DEFAULT
    
    try:
        response = requests.get(
            f'{URL_ACORTADOR}/api/link-dinamico/{campana_id}',
            timeout=5
        )
        data = response.json()
        
        if data['status'] == 'ok':
            return data['url_corta']
        else:
            print(f"Error obteniendo link: {data.get('message')}")
            return None
    except Exception as e:
        print(f"Error conectando con acortador: {e}")
        return None
```

### 2️⃣ Modificar función reemplazar_variables

```python
# Buscar la función reemplazar_variables (línea ~70)

def reemplazar_variables(mensaje, row_data, link_dinamico=None):
    """Reemplaza todas las variables en el mensaje con datos de la fila"""
    mensaje_final = mensaje
    
    # Reemplaza cada columna disponible en el mensaje
    for columna, valor in row_data.items():
        placeholder = "{" + columna + "}"
        if placeholder in mensaje_final:
            mensaje_final = mensaje_final.replace(placeholder, str(valor))
    
    # NUEVO: Reemplazar variable {link}
    if link_dinamico and '{link}' in mensaje_final:
        mensaje_final = mensaje_final.replace('{link}', link_dinamico)
    
    return mensaje_final
```

### 3️⃣ Modificar función enviar_sms

```python
# Buscar función enviar_sms (línea ~80)

def enviar_sms(numero, mensaje, row_data=None, link_dinamico=None):
    """Envía un SMS individual con sistema de ráfagas"""
    
    # Si hay datos adicionales, reemplazar variables
    if row_data:
        mensaje_procesado = reemplazar_variables(mensaje, row_data, link_dinamico)
    else:
        mensaje_procesado = mensaje
        # Si solo hay link sin row_data
        if link_dinamico and '{link}' in mensaje_procesado:
            mensaje_procesado = mensaje_procesado.replace('{link}', link_dinamico)
    
    # ... resto del código sin cambios ...
```

### 4️⃣ Modificar función procesar_en_background

```python
# Dentro del endpoint /enviar, modificar la función procesar_en_background

def procesar_en_background():
    try:
        # NUEVO: Obtener campaña_id del formulario
        campana_id = request.form.get('campana_id')
        
        # Contador para rotación
        contador_mensajes = 0
        link_actual = None
        
        for idx, row in df.iterrows():
            numero = validar_numero_colombiano(row["numero"])
            
            if not numero:
                print(f"⚠ Número inválido en fila {idx + 1}: {row['numero']}")
                with proceso_lock:
                    proceso_activo["procesados"] += 1
                    proceso_activo["fallidos"] += 1
                continue
            
            # NUEVO: Obtener link dinámico si el mensaje contiene {link}
            link_dinamico = None
            if '{link}' in mensaje:
                # Obtener nuevo link cada 15 mensajes o si no hay link
                if contador_mensajes % 15 == 0 or link_actual is None:
                    link_dinamico = obtener_link_dinamico(campana_id)
                    link_actual = link_dinamico
                    print(f"🔗 Nuevo link obtenido: {link_dinamico}")
                else:
                    link_dinamico = link_actual
            
            # Convertir fila a diccionario
            row_data = row.to_dict()
            
            # Enviar SMS con link dinámico
            resultado = enviar_sms(numero, mensaje, row_data, link_dinamico)
            
            contador_mensajes += 1
            
            # Guardar detalle
            with proceso_lock:
                proceso_activo["detalles"].append(resultado)
        
        # ... resto sin cambios ...
```

---

## 🎨 Modificación del Frontend (index.html)

### Agregar selector de campaña en el formulario

```html
<!-- Después del campo de archivo (línea ~450) -->

<div class="form-group">
    <label>🔗 Campaña de URLs (Opcional)</label>
    <select name="campana_id" id="campana_id">
        <option value="">Sin link dinámico</option>
    </select>
    <div class="helper-text">
        Selecciona una campaña para usar links dinámicos con {link}
    </div>
</div>
```

### JavaScript para cargar campañas

```javascript
// Al final del script, antes del cierre (línea ~800)

// Cargar campañas del acortador
async function cargarCampanasAcortador() {
    try {
        const response = await fetch('URL_DEL_ACORTADOR/api/campanas');
        const campanas = await response.json();
        
        const select = document.getElementById('campana_id');
        
        campanas.forEach(c => {
            const option = document.createElement('option');
            option.value = c.id;
            option.textContent = `${c.nombre} (${c.total_urls} URLs)`;
            select.appendChild(option);
        });
    } catch (error) {
        console.log('No se pudieron cargar campañas del acortador');
    }
}

// Llamar al cargar la página
cargarCampanasAcortador();
```

---

## ⚙️ Variables de Entorno

### En Render (SMS Marketing):

```
URL_ACORTADOR = https://tudominio.com
```

### En Render (Acortador):

```
DOMINIO = tudominio.com
```

---

## 📝 Ejemplo de Uso Completo

### Paso 1: Crear Campaña en el Acortador

```
Panel del Acortador:
─────────────────────
Nombre: Pagos Davivienda
URL Destino: https://bit.ly/pago123
Rotar cada: 15 mensajes
Cantidad: 10 URLs

[Crear Campaña]

✅ Campaña creada con ID: 1
```

### Paso 2: Preparar Archivo CSV

```csv
numero,nombre,monto
3001234567,Juan Pérez,19900
3109876543,María López,25000
3201122334,Carlos Ruiz,18500
```

### Paso 3: Mensaje en SMS Marketing

```
Davivienda te notifica; transaccion realizada por ${monto}, 
si no reconoces este movimiento cancela: {link}
```

### Paso 4: Seleccionar Campaña

```
Panel SMS Marketing:
────────────────────
Campaña de URLs: [Pagos Davivienda (10 URLs)]
```

### Paso 5: Resultado

```
SMS enviados:

Mensaje 1-15:
"Davivienda te notifica; transaccion realizada por $19900, 
si no reconoces este movimiento cancela: paga.me/a1b2c"

Mensaje 16-30:
"Davivienda te notifica; transaccion realizada por $25000, 
si no reconoces este movimiento cancela: paga.me/x9y8z"

Mensaje 31-45:
"Davivienda te notifica; transaccion realizada por $18500, 
si no reconoces este movimiento cancela: paga.me/m5n6p"
```

---

## 🔍 Testing

### Prueba 1: Sin Link Dinámico

```
Mensaje: "Hola {nombre}, tu deuda es ${monto}"
Campaña: [Sin link dinámico]

Resultado: Funciona como antes (sin cambios)
```

### Prueba 2: Con Link Dinámico

```
Mensaje: "Paga aquí: {link}"
Campaña: [Pagos Davivienda]

Resultado: 
- Mensaje 1-15: "Paga aquí: paga.me/a1b2c"
- Mensaje 16-30: "Paga aquí: paga.me/x9y8z"
```

### Prueba 3: Mixto

```
Mensaje: "Hola {nombre}, paga ${monto} en: {link}"
Campaña: [Pagos Davivienda]

Resultado:
- Reemplaza nombre y monto del CSV
- Agrega link dinámico del acortador
```

---

## 🚀 Deploy Completo

### 1️⃣ Deploy Acortador

```bash
# Crear repositorio en GitHub
git init
git add .
git commit -m "Acortador de URLs dinámico"
git remote add origin https://github.com/usuario/url-shortener.git
git push -u origin main

# En Render:
# - New Web Service
# - Connect repository
# - Auto-detecta render.yaml
# - Deploy
```

### 2️⃣ Configurar Dominio

```
1. Comprar dominio (ej: paga.me)
2. En Namecheap/GoDaddy:
   - DNS Settings
   - A Record: @ → IP de Render
   O
   - CNAME: @ → tu-app.onrender.com
3. En Render:
   - Settings → Custom Domains
   - Add: paga.me
4. Esperar propagación (24-48h)
```

### 3️⃣ Actualizar SMS Marketing

```bash
# Modificar app.py según guía
# Modificar index.html según guía
# Commit y push

git add app.py templates/index.html
git commit -m "Integración con acortador de URLs"
git push origin main

# En Render (SMS Marketing):
# - Settings → Environment
# - Add: URL_ACORTADOR = https://paga.me
# - Manual Deploy
```

### 4️⃣ Verificación

```
✅ Acortador funciona: https://paga.me
✅ SMS Marketing funciona: https://sms.onrender.com
✅ Variable {link} se reemplaza correctamente
✅ URLs rotan cada 15 mensajes
✅ Redirección funciona al hacer click
```

---

## 📊 Monitoreo

### Dashboard del Acortador
```
Campañas: 3
URLs: 30
SMS Enviados: 234
Clicks: 189
```

### Dashboard SMS
```
SMS Enviados: 234
Fallidos: 5
Tasa Éxito: 98%
```

---

## 🐛 Troubleshooting

### Error: "No se pudo obtener link dinámico"

**Causa:** Acortador no responde
**Solución:**
1. Verificar que el acortador esté desplegado
2. Verificar variable `URL_ACORTADOR`
3. Verificar que la campaña exista

### Error: "Variable {link} no se reemplaza"

**Causa:** No se seleccionó campaña
**Solución:**
1. Seleccionar campaña en el dropdown
2. Verificar que el mensaje contenga {link}

### Links no rotan

**Causa:** No se está registrando el uso
**Solución:**
1. Verificar que la integración esté completa
2. Revisar logs del acortador

---

## ✅ Checklist de Integración

- [ ] ✅ Acortador desplegado en Render
- [ ] ✅ Dominio configurado y funcionando
- [ ] ✅ SMS Marketing modificado
- [ ] ✅ Variable URL_ACORTADOR configurada
- [ ] ✅ Campaña de prueba creada
- [ ] ✅ Prueba con 30 números (2 rotaciones)
- [ ] ✅ Verificar clicks en dashboard
- [ ] ✅ Confirmar redirección funciona

---

¡Integración completa! 🎉
