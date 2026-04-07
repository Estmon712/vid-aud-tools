# Convertidor de Audio ⇄ Video 🎵🎬

Una aplicación de escritorio moderna y completa para convertir entre archivos de audio y video en ambas direcciones.

## Características ✨

- **Interfaz moderna** con CustomTkinter (tema oscuro)
- **Dos modos de conversión**:
  - 🎵→🎬 **Audio a Video**: Convierte archivos de audio en videos con imagen de fondo
  - 🎬→🎵 **Video a Audio**: Extrae el audio de archivos de video
- **Pestañas intuitivas** - Cambia fácilmente entre modos
- **Múltiples formatos soportados**
- **Barra de progreso** en tiempo real
- **Procesamiento en segundo plano** - La interfaz no se congela
- **Imagen opcional** para Audio→Video (usa fondo negro por defecto)
- **Selección de formato** para Video→Audio (MP3, WAV, OGG, FLAC)

## Formatos Soportados 📁

### Audio
- MP3
- WAV
- OGG
- FLAC
- M4A
- AAC

### Video
- MP4
- AVI
- MOV
- MKV
- FLV
- WMV
- WEBM

### Imágenes (para Audio→Video)
- PNG
- JPG/JPEG
- BMP
- GIF

## Instalación 📦

### 1. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación

**Opción A - Doble clic (Windows):**
```
Haz doble clic en ejecutar.bat
```

**Opción B - Línea de comandos:**
```bash
python converter_app.py
```

## Uso 🚀

### Audio → Video 🎵➡️🎬

1. **Selecciona la pestaña "Audio → Video"**
2. **Selecciona un archivo de audio** - Haz clic en "Seleccionar Audio"
3. **Selecciona una imagen (opcional)** - Si no seleccionas, se usará fondo negro
4. **Convierte** - Haz clic en "Convertir a Video" y elige dónde guardar

### Video → Audio 🎬➡️🎵

1. **Selecciona la pestaña "Video → Audio"**
2. **Selecciona un archivo de video** - Haz clic en "Seleccionar Video"
3. **Elige el formato de audio** - MP3, WAV, OGG o FLAC
4. **Extrae** - Haz clic en "Extraer Audio" y elige dónde guardar

## Requisitos del Sistema 💻

- Python 3.7 o superior
- Windows, macOS o Linux
- Espacio en disco suficiente para los archivos de salida

## Tecnologías Utilizadas 🛠️

- **CustomTkinter** - Interfaz gráfica moderna y atractiva
- **MoviePy** - Procesamiento de audio y video
- **Pillow** - Manejo de imágenes

## Archivos del Proyecto 📂

- `converter_app.py` - Aplicación principal con ambas funcionalidades
- `audio_to_video.py` - Versión anterior (solo Audio→Video)
- `requirements.txt` - Dependencias necesarias
- `ejecutar.bat` - Script de ejecución rápida (Windows)
- `README.md` - Este archivo
- `GUIA_RAPIDA.md` - Guía rápida de uso

## Notas 📝

- La conversión puede tardar dependiendo de la duración del archivo
- Los videos de salida son en formato MP4 con codec H.264
- La resolución por defecto para Audio→Video es 1280x720 (HD)
- Si usas una imagen en Audio→Video, se ajustará a la duración del audio
- Video→Audio extrae el audio sin pérdida de calidad

## Solución de Problemas 🔧

### Error de instalación

```bash
# Actualiza pip primero
python -m pip install --upgrade pip

# Instala las dependencias una por una
pip install customtkinter
pip install moviepy
pip install Pillow
```

### El video no tiene audio

Si intentas extraer audio de un video sin pista de audio, recibirás un error. Verifica que tu video tenga audio.

### Error de conversión

- Verifica que el archivo no esté corrupto
- Asegúrate de tener espacio en disco
- Intenta con un archivo más pequeño primero
- Cierra otros programas que puedan estar usando el archivo

## Capturas de Pantalla 📸

La aplicación incluye:
- Interfaz con pestañas para cambiar entre modos
- Botones grandes y claros
- Indicadores visuales con emojis
- Barras de progreso en tiempo real
- Mensajes de estado informativos

---

**¡Disfruta convirtiendo tus archivos multimedia!** 🎉

Creado con ❤️ usando Python y CustomTkinter
