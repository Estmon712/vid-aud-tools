# Estructura del Proyecto 📂

```
Video to audio/
│
├── 📄 converter_app.py          ⭐ APLICACIÓN PRINCIPAL (Audio ⇄ Video)
│   └── Interfaz con pestañas para ambas conversiones
│
├── 📄 audio_to_video.py         📦 Versión anterior (solo Audio → Video)
│   └── Mantener como respaldo
│
├── 📄 requirements.txt          📋 Dependencias del proyecto
│   ├── customtkinter
│   ├── moviepy
│   └── Pillow
│
├── 📄 ejecutar.bat              🚀 Script de ejecución rápida (Windows)
│   └── Instala dependencias y ejecuta converter_app.py
│
├── 📄 README.md                 📖 Documentación completa
│   ├── Características
│   ├── Instalación
│   ├── Uso detallado
│   └── Solución de problemas
│
└── 📄 GUIA_RAPIDA.md           ⚡ Guía rápida de uso
    ├── Pasos para Audio → Video
    ├── Pasos para Video → Audio
    ├── Tips y trucos
    └── Ejemplos de uso

```

## Archivos Principales

### 🎯 converter_app.py
**Aplicación principal con dos modos:**
- **Pestaña 1**: Audio → Video
  - Convierte archivos de audio a video
  - Opción de agregar imagen de fondo
  - Salida: MP4 (1280x720, H.264)
  
- **Pestaña 2**: Video → Audio
  - Extrae audio de archivos de video
  - Selección de formato (MP3, WAV, OGG, FLAC)
  - Mantiene calidad del audio original

### 📦 audio_to_video.py
Versión anterior con solo la funcionalidad Audio → Video.
Se mantiene como respaldo.

## Cómo Usar

### Método 1: Doble clic (Recomendado)
```
1. Doble clic en ejecutar.bat
2. Esperar instalación (primera vez)
3. ¡Usar la aplicación!
```

### Método 2: Línea de comandos
```bash
# Instalar dependencias (primera vez)
pip install -r requirements.txt

# Ejecutar aplicación
python converter_app.py
```

## Dependencias

| Librería | Versión | Propósito |
|----------|---------|-----------|
| customtkinter | 5.2.2+ | Interfaz gráfica moderna |
| moviepy | 2.2.1+ | Procesamiento audio/video |
| Pillow | 11.3.0+ | Manejo de imágenes |

## Funcionalidades

### ✅ Audio → Video
- [x] Selección de archivo de audio
- [x] Imagen de fondo opcional
- [x] Fondo negro por defecto
- [x] Barra de progreso
- [x] Proceso en segundo plano
- [x] Salida en MP4

### ✅ Video → Audio
- [x] Selección de archivo de video
- [x] Múltiples formatos de salida
- [x] Extracción sin pérdida
- [x] Barra de progreso
- [x] Proceso en segundo plano
- [x] Validación de pista de audio

## Formatos Soportados

### Entrada - Audio
`MP3` `WAV` `OGG` `FLAC` `M4A` `AAC`

### Entrada - Video
`MP4` `AVI` `MOV` `MKV` `FLV` `WMV` `WEBM`

### Entrada - Imágenes
`PNG` `JPG` `JPEG` `BMP` `GIF`

### Salida - Video
`MP4` (H.264, AAC, 1280x720)

### Salida - Audio
`MP3` `WAV` `OGG` `FLAC`

## Características Técnicas

### Interfaz
- **Framework**: CustomTkinter
- **Tema**: Oscuro
- **Diseño**: Pestañas (TabView)
- **Componentes**: Botones, Labels, ProgressBar, RadioButtons

### Procesamiento
- **Motor**: MoviePy
- **Threading**: Procesamiento en segundo plano
- **Codec Video**: libx264
- **Codec Audio**: AAC (192kbps)
- **FPS**: 24
- **Resolución**: 1280x720

## Notas Importantes

⚠️ **Primera ejecución**: La instalación de dependencias puede tardar 1-2 minutos

⚠️ **Conversión**: El tiempo depende de la duración del archivo
- Audio corto (1-3 min): ~30 segundos
- Audio medio (5-10 min): ~1-2 minutos
- Audio largo (30+ min): ~5-10 minutos

⚠️ **Espacio en disco**: Asegúrate de tener suficiente espacio
- Video MP4: ~1-2 MB por minuto
- Audio MP3: ~1 MB por minuto
- Audio WAV: ~10 MB por minuto

## Próximas Mejoras (Opcional)

- [ ] Selección de resolución de video
- [ ] Ajuste de calidad de audio
- [ ] Vista previa de imagen/video
- [ ] Conversión por lotes
- [ ] Historial de conversiones
- [ ] Temas personalizables
- [ ] Soporte para subtítulos

---

**Estado del Proyecto**: ✅ Funcional y listo para usar

**Última actualización**: 2026-01-13
