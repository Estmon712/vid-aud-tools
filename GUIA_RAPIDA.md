# Guía Rápida de Uso 🚀

## Cómo ejecutar la aplicación

### Opción 1: Doble clic en el archivo .bat (Más fácil)
1. Haz doble clic en `ejecutar.bat`
2. Espera a que se instalen las dependencias (solo la primera vez)
3. La aplicación se abrirá automáticamente

### Opción 2: Desde la terminal
```bash
python converter_app.py
```

---

## 🎵 → 🎬 Audio a Video

### Pasos:

1. **Abre la pestaña "Audio → Video"** (primera pestaña)

2. **Seleccionar Audio** 📁
   - Haz clic en "Seleccionar Audio"
   - Busca tu archivo MP3, WAV, OGG, FLAC, etc.
   - Verás un ✓ verde cuando se seleccione

3. **Seleccionar Imagen (Opcional)** 🖼️
   - Haz clic en "Seleccionar Imagen"
   - Elige una imagen PNG, JPG, etc.
   - Si no seleccionas nada, se usará fondo negro

4. **Convertir** ✨
   - Haz clic en "Convertir a Video"
   - Elige dónde guardar el archivo MP4
   - Espera a que termine (verás la barra de progreso)
   - ¡Listo! Tu video está guardado

---

## 🎬 → 🎵 Video a Audio

### Pasos:

1. **Abre la pestaña "Video → Audio"** (segunda pestaña)

2. **Seleccionar Video** 🎬
   - Haz clic en "Seleccionar Video"
   - Busca tu archivo MP4, AVI, MOV, MKV, etc.
   - Verás un ✓ verde cuando se seleccione

3. **Elegir Formato de Audio** 🎵
   - Selecciona el formato que prefieras:
     - **MP3** - Más común, compatible con todo
     - **WAV** - Alta calidad, sin compresión
     - **OGG** - Buena calidad, menor tamaño
     - **FLAC** - Máxima calidad, sin pérdida

4. **Extraer Audio** 🎵
   - Haz clic en "Extraer Audio"
   - Elige dónde guardar el archivo
   - Espera a que termine (verás la barra de progreso)
   - ¡Listo! Tu audio está extraído

---

## Características de la Interfaz

✅ **Pestañas** - Cambia fácilmente entre Audio→Video y Video→Audio
✅ **Barra de progreso** - Visualiza el estado en tiempo real
✅ **Indicadores visuales** - Emojis y colores para mejor experiencia
✅ **Proceso en segundo plano** - La ventana no se congela
✅ **Mensajes claros** - Sabrás exactamente qué está pasando

---

## Formatos Soportados

### 🎵 Audio
- MP3, WAV, OGG, FLAC, M4A, AAC

### 🎬 Video
- MP4, AVI, MOV, MKV, FLV, WMV, WEBM

### 🖼️ Imágenes (para Audio→Video)
- PNG, JPG, JPEG, BMP, GIF

---

## Solución Rápida de Problemas

### ❌ La aplicación no se abre
```bash
pip install --upgrade customtkinter moviepy Pillow
```

### ❌ Error: "El video no contiene pista de audio"
- Tu video no tiene audio. Verifica con un reproductor de video.

### ❌ Error durante la conversión
- Verifica que el archivo no esté corrupto
- Asegúrate de tener espacio en disco
- Intenta con un archivo más pequeño primero

### ❌ La conversión tarda mucho
- Es normal para archivos largos
- Un audio/video de 5 minutos puede tardar 1-2 minutos
- Ten paciencia y no cierres la aplicación

---

## Tips y Trucos 💡

### Para Audio → Video:
- **Sin imagen**: Perfecto para podcasts o música
- **Con imagen**: Ideal para portadas de álbumes o fondos artísticos
- **Resolución**: El video será 1280x720 (HD)
- **Calidad**: Audio AAC a 192kbps

### Para Video → Audio:
- **MP3**: Mejor para música y compatibilidad universal
- **WAV**: Mejor para edición profesional
- **FLAC**: Mejor para archivar sin pérdida de calidad
- **OGG**: Buen balance entre calidad y tamaño

---

## Ejemplos de Uso

### Caso 1: Subir música a YouTube
1. Usa **Audio → Video**
2. Selecciona tu MP3
3. Agrega una imagen de portada
4. Convierte y sube a YouTube

### Caso 2: Extraer audio de un video de YouTube
1. Descarga el video
2. Usa **Video → Audio**
3. Selecciona formato MP3
4. Extrae el audio

### Caso 3: Crear video para Instagram Stories
1. Usa **Audio → Video**
2. Selecciona tu audio
3. Agrega una imagen vertical (9:16)
4. Convierte y comparte

---

**¡Disfruta de la aplicación!** 🎉

Si tienes problemas, revisa el archivo `README.md` para más detalles.
