# Solución de Problemas - Convertidor Audio ⇄ Video

## Problema: "No pasa nada al extraer audio"

### Causa
Este problema puede ocurrir por varias razones:
1. Error silencioso en el proceso de conversión
2. Problema con los imports de MoviePy
3. El video no tiene pista de audio
4. Archivo de video corrupto

### Solución Implementada

He actualizado el código con:

✅ **Mensajes de debugging detallados**
- Ahora verás mensajes en la consola mostrando cada paso
- Si hay un error, aparecerá el mensaje exacto

✅ **Mejor manejo de errores**
- Captura de excepciones completa con traceback
- Mensajes de error más descriptivos

✅ **Corrección de imports**
- Imports de MoviePy simplificados
- Eliminados caracteres Unicode que causaban problemas

### Cómo Verificar que Funciona

1. **Ejecuta la aplicación desde la terminal**:
   ```bash
   python converter_app.py
   ```

2. **Cuando hagas clic en "Extraer Audio", verás en la consola**:
   ```
   ==================================================
   INICIANDO EXTRACCION DE AUDIO
   ==================================================
   Video path: C:\ruta\a\tu\video.mp4
   Output path: C:\ruta\a\salida\audio.mp3
   Cargando video...
   [OK] Video cargado. Duracion: 120.5s
   Extrayendo audio...
   Audio clip: <moviepy.audio.AudioClip.AudioClip object>
   [OK] Audio extraido. Duracion: 120.5s
   Guardando audio en: C:\ruta\a\salida\audio.mp3
   [OK] Audio guardado exitosamente
   [OK] Clips cerrados
   ==================================================
   EXTRACCION COMPLETADA EXITOSAMENTE
   ==================================================
   ```

3. **Si hay un error, verás**:
   ```
   ==================================================
   [ERROR] ERROR EN LA EXTRACCION
   ==================================================
   Error: [mensaje del error]
   Traceback: [detalles técnicos]
   ==================================================
   ```

---

## Otros Problemas Comunes

### 1. "No module named 'moviepy'"

**Solución**:
```bash
pip install --upgrade moviepy
```

### 2. "El video no contiene pista de audio"

**Causa**: Tu video realmente no tiene audio.

**Solución**:
- Verifica el video en un reproductor (VLC, Windows Media Player)
- Asegúrate de que el video tenga sonido
- Intenta con otro video

### 3. La aplicación se congela

**Causa**: Archivo muy grande o proceso largo.

**Solución**:
- Ten paciencia, especialmente con videos largos
- Revisa la consola para ver el progreso
- No cierres la aplicación mientras procesa

### 4. Error de encoding (UnicodeEncodeError)

**Causa**: Caracteres especiales en rutas o nombres de archivo.

**Solución**:
- Evita caracteres especiales en nombres de archivo (ñ, á, é, etc.)
- Usa rutas simples sin espacios si es posible
- Ya está corregido en la versión actual

### 5. La barra de progreso no se mueve

**Causa**: El proceso está trabajando pero la UI no se actualiza.

**Solución**:
- Revisa la consola para ver el progreso real
- Espera a que termine el proceso
- Si no hay mensajes en la consola, puede haber un error

---

## Debugging Paso a Paso

Si sigues teniendo problemas:

### Paso 1: Verifica MoviePy
```bash
python -c "from moviepy import VideoFileClip; print('MoviePy OK')"
```

### Paso 2: Prueba con un video simple
1. Usa un video corto (menos de 1 minuto)
2. Asegúrate de que tenga audio
3. Usa formato MP4

### Paso 3: Revisa la consola
1. Ejecuta desde terminal: `python converter_app.py`
2. Intenta extraer audio
3. Lee los mensajes en la consola
4. Copia el error completo si aparece

### Paso 4: Prueba manualmente
```python
from moviepy import VideoFileClip

# Reemplaza con tu ruta
video = VideoFileClip("C:/ruta/a/tu/video.mp4")
print(f"Duracion: {video.duration}s")
print(f"Audio: {video.audio}")

if video.audio:
    video.audio.write_audiofile("test_output.mp3")
    print("Exito!")
else:
    print("El video no tiene audio")
```

---

## Información de Versiones

### Versiones Recomendadas
- Python: 3.7 o superior
- MoviePy: 2.0.0 o superior
- CustomTkinter: 5.2.0 o superior

### Verificar Versiones
```bash
python --version
pip show moviepy
pip show customtkinter
```

---

## Contacto y Ayuda

Si el problema persiste:

1. **Revisa los logs en la consola**
2. **Anota el mensaje de error exacto**
3. **Verifica que el video tenga audio**
4. **Prueba con un video diferente**
5. **Reinstala las dependencias**:
   ```bash
   pip uninstall moviepy customtkinter
   pip install moviepy customtkinter
   ```

---

## Cambios Recientes (v1.1)

✅ Agregados mensajes de debugging detallados
✅ Corregidos problemas de encoding Unicode
✅ Mejorado manejo de errores con traceback completo
✅ Simplificados imports de MoviePy
✅ Agregada validación de pista de audio

---

**Última actualización**: 2026-01-13
**Versión**: 1.1
