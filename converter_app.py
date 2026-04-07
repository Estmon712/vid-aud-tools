import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import threading
import traceback

# Importar MoviePy con manejo de errores mejorado
try:
    from moviepy import AudioFileClip, ImageClip, ColorClip, VideoFileClip
    print("[OK] MoviePy importado correctamente")
except ImportError as e:
    print(f"[ERROR] No se pudo importar MoviePy: {e}")
    print("[INFO] Instala con: pip install moviepy")
    raise

from PIL import Image, ImageTk

class ProgressBarLogger:
    """Logger personalizado para capturar progreso de moviepy y mostrarlo en GUI"""
    def __init__(self, update_callback):
        self.update_callback = update_callback
        self.last_message = ""
    
    def __call__(self, message=None, progress=None):
        if progress is not None:
            # Capturar progreso (0.0 a 1.0)
            self.update_callback(progress, message or self.last_message)
        if message:
            self.last_message = message
    
    def info(self, message):
        print(f"[MoviePy] {message}")
    
    def error(self, message):
        print(f"[MoviePy ERROR] {message}")
    
    def warning(self, message):
        print(f"[MoviePy WARNING] {message}")

class MediaConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración de la ventana
        self.title("Convertidor de Audio ⇄ Video")
        self.geometry("750x650")
        self.resizable(False, False)
        
        # Tema
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Variables
        self.reset_variables()
        
        # Crear interfaz
        self.create_widgets()
        
    def reset_variables(self):
        """Resetear todas las variables"""
        self.audio_path = None
        self.image_path = None
        self.video_path = None
        self.output_path = None
        
    def create_widgets(self):
        # Título principal
        title_label = ctk.CTkLabel(
            self,
            text="🎵 Convertidor Multimedia 🎬",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Crear TabView para las dos funcionalidades
        self.tabview = ctk.CTkTabview(self, width=680, height=520)
        self.tabview.pack(padx=30, pady=10)
        
        # Crear pestañas
        self.tabview.add("Audio → Video")
        self.tabview.add("Video → Audio")
        
        # Configurar cada pestaña
        self.setup_audio_to_video_tab()
        self.setup_video_to_audio_tab()
        
        # Footer
        footer_label = ctk.CTkLabel(
            self,
            text="Formatos: MP3, WAV, OGG, FLAC | MP4, AVI, MOV, MKV | PNG, JPG",
            font=ctk.CTkFont(size=10),
            text_color="gray50"
        )
        footer_label.pack(pady=10)
    
    def setup_audio_to_video_tab(self):
        """Configurar pestaña de Audio a Video"""
        tab = self.tabview.tab("Audio → Video")
        
        # Frame principal
        main_frame = ctk.CTkFrame(tab, corner_radius=15, fg_color="transparent")
        main_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Sección de Audio
        audio_label = ctk.CTkLabel(
            main_frame,
            text="1. Selecciona el archivo de audio",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        audio_label.pack(pady=(20, 10))
        
        self.audio_button = ctk.CTkButton(
            main_frame,
            text="📁 Seleccionar Audio",
            command=self.select_audio,
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=10
        )
        self.audio_button.pack(pady=5)
        
        self.audio_label_info = ctk.CTkLabel(
            main_frame,
            text="No se ha seleccionado ningún archivo",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.audio_label_info.pack(pady=5)
        
        # Separador
        separator1 = ctk.CTkFrame(main_frame, height=2, fg_color="gray30")
        separator1.pack(pady=15, padx=50, fill="x")
        
        # Sección de Imagen
        image_label = ctk.CTkLabel(
            main_frame,
            text="2. Selecciona una imagen de fondo (opcional)",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        image_label.pack(pady=(10, 10))
        
        self.image_button = ctk.CTkButton(
            main_frame,
            text="🖼️ Seleccionar Imagen",
            command=self.select_image,
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=10,
            fg_color="#2B5B84",
            hover_color="#1E4060"
        )
        self.image_button.pack(pady=5)
        
        self.image_label_info = ctk.CTkLabel(
            main_frame,
            text="Opcional - Se usará fondo negro si no seleccionas",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.image_label_info.pack(pady=5)
        
        # Separador
        separator2 = ctk.CTkFrame(main_frame, height=2, fg_color="gray30")
        separator2.pack(pady=15, padx=50, fill="x")
        
        # Sección de conversión
        convert_label = ctk.CTkLabel(
            main_frame,
            text="3. Convierte tu audio a video",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        convert_label.pack(pady=(10, 10))
        
        self.convert_av_button = ctk.CTkButton(
            main_frame,
            text="✨ Convertir a Video",
            command=self.convert_audio_to_video,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color="#28A745",
            hover_color="#218838"
        )
        self.convert_av_button.pack(pady=10)
        
        # Barra de progreso
        self.progress_bar_av = ctk.CTkProgressBar(main_frame, width=400, height=20)
        self.progress_bar_av.pack(pady=10)
        self.progress_bar_av.set(0)
        
        # Label de porcentaje
        self.progress_percent_av = ctk.CTkLabel(
            main_frame,
            text="0%",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="white"
        )
        self.progress_percent_av.pack(pady=2)
        
        # Label de estado
        self.status_label_av = ctk.CTkLabel(
            main_frame,
            text="Esperando...",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        self.status_label_av.pack(pady=5)
    
    def setup_video_to_audio_tab(self):
        """Configurar pestaña de Video a Audio"""
        tab = self.tabview.tab("Video → Audio")
        
        # Frame principal
        main_frame = ctk.CTkFrame(tab, corner_radius=15, fg_color="transparent")
        main_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Sección de Video
        video_label = ctk.CTkLabel(
            main_frame,
            text="1. Selecciona el archivo de video",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        video_label.pack(pady=(40, 10))
        
        self.video_button = ctk.CTkButton(
            main_frame,
            text="🎬 Seleccionar Video",
            command=self.select_video,
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=10
        )
        self.video_button.pack(pady=5)
        
        self.video_label_info = ctk.CTkLabel(
            main_frame,
            text="No se ha seleccionado ningún archivo",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.video_label_info.pack(pady=5)
        
        # Separador
        separator = ctk.CTkFrame(main_frame, height=2, fg_color="gray30")
        separator.pack(pady=25, padx=50, fill="x")
        
        # Sección de formato de audio
        format_label = ctk.CTkLabel(
            main_frame,
            text="2. Selecciona el formato de audio",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        format_label.pack(pady=(10, 10))
        
        # Frame para los botones de formato
        format_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        format_frame.pack(pady=10)
        
        self.audio_format = ctk.StringVar(value="mp3")
        
        formats = [
            ("MP3", "mp3", "#1DB954"),
            ("WAV", "wav", "#4A90E2"),
            ("OGG", "ogg", "#E94B3C"),
            ("FLAC", "flac", "#9B59B6")
        ]
        
        for i, (text, value, color) in enumerate(formats):
            btn = ctk.CTkRadioButton(
                format_frame,
                text=text,
                variable=self.audio_format,
                value=value,
                font=ctk.CTkFont(size=13, weight="bold"),
                fg_color=color,
                hover_color=color
            )
            btn.grid(row=0, column=i, padx=15, pady=5)
        
        # Separador
        separator2 = ctk.CTkFrame(main_frame, height=2, fg_color="gray30")
        separator2.pack(pady=25, padx=50, fill="x")
        
        # Sección de conversión
        convert_label = ctk.CTkLabel(
            main_frame,
            text="3. Extrae el audio del video",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        convert_label.pack(pady=(10, 10))
        
        self.convert_va_button = ctk.CTkButton(
            main_frame,
            text="🎵 Extraer Audio",
            command=self.convert_video_to_audio,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color="#FF6B6B",
            hover_color="#EE5A52"
        )
        self.convert_va_button.pack(pady=10)
        
        # Barra de progreso
        self.progress_bar_va = ctk.CTkProgressBar(main_frame, width=400, height=20)
        self.progress_bar_va.pack(pady=10)
        self.progress_bar_va.set(0)
        
        # Label de porcentaje
        self.progress_percent_va = ctk.CTkLabel(
            main_frame,
            text="0%",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="white"
        )
        self.progress_percent_va.pack(pady=2)
        
        # Label de estado
        self.status_label_va = ctk.CTkLabel(
            main_frame,
            text="Esperando...",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        self.status_label_va.pack(pady=5)
    
    # ==================== FUNCIONES PARA AUDIO → VIDEO ====================
    
    def select_audio(self):
        """Seleccionar archivo de audio"""
        filetypes = (
            ('Archivos de Audio', '*.mp3 *.wav *.ogg *.flac *.m4a *.aac'),
            ('Todos los archivos', '*.*')
        )
        
        filename = filedialog.askopenfilename(
            title='Selecciona un archivo de audio',
            filetypes=filetypes
        )
        
        if filename:
            self.audio_path = filename
            self.audio_label_info.configure(
                text=f"✓ {os.path.basename(filename)}",
                text_color="#28A745"
            )
    
    def select_image(self):
        """Seleccionar imagen de fondo"""
        filetypes = (
            ('Archivos de Imagen', '*.png *.jpg *.jpeg *.bmp *.gif'),
            ('Todos los archivos', '*.*')
        )
        
        filename = filedialog.askopenfilename(
            title='Selecciona una imagen',
            filetypes=filetypes
        )
        
        if filename:
            self.image_path = filename
            self.image_label_info.configure(
                text=f"✓ {os.path.basename(filename)}",
                text_color="#28A745"
            )
    
    def convert_audio_to_video(self):
        """Convertir audio a video"""
        if not self.audio_path:
            messagebox.showerror("Error", "Por favor, selecciona un archivo de audio primero")
            return
        
        # Seleccionar ubicación de guardado
        output_file = filedialog.asksaveasfilename(
            defaultextension=".mp4",
            filetypes=[("Video MP4", "*.mp4"), ("Todos los archivos", "*.*")],
            title="Guardar video como"
        )
        
        if not output_file:
            return
        
        self.output_path = output_file
        
        # Deshabilitar botón de conversión
        self.convert_av_button.configure(state="disabled")
        self.status_label_av.configure(text="Convirtiendo...", text_color="orange")
        self.progress_bar_av.set(0)
        self.progress_percent_av.configure(text="0%")
        
        # Ejecutar conversión en un hilo separado
        thread = threading.Thread(target=self.perform_audio_to_video_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_audio_to_video_conversion(self):
        """Realizar la conversión de audio a video en segundo plano"""
        try:
            # Actualizar progreso
            self.update_progress_av(0.2, "Cargando audio...")
            
            # Cargar audio
            audio_clip = AudioFileClip(self.audio_path)
            duration = audio_clip.duration
            
            self.update_progress_av(0.4, "Procesando imagen...")
            
            # Crear o cargar imagen
            if self.image_path:
                image_clip = ImageClip(self.image_path, duration=duration)
            else:
                image_clip = ColorClip(size=(1280, 720), color=(0, 0, 0), duration=duration)
            
            self.update_progress_av(0.6, "Combinando audio y video...")
            
            # Combinar audio con imagen
            video_clip = image_clip.set_audio(audio_clip)
            
            self.update_progress_av(0.8, "Guardando video...")
            
            # Guardar video con barra de progreso en consola
            print("\n[INFO] Procesando video - Barra de progreso en consola:")
            
            def video_progress_callback(current, total):
                if total > 0:
                    progress = 0.8 + (current / total) * 0.19
                    percent = int((current / total) * 100)
                    self.update_progress_av(progress, f"Guardando video... {percent}%")
            
            video_clip.write_videofile(
                self.output_path,
                fps=24,
                codec='libx264',
                audio_codec='aac'
            )
            print("[OK] Video procesado\n")
            
            # Cerrar clips
            audio_clip.close()
            image_clip.close()
            video_clip.close()
            
            self.update_progress_av(1.0, "¡Conversión completada!")
            
            # Mostrar mensaje de éxito
            self.after(100, lambda: messagebox.showinfo(
                "Éxito",
                f"Video creado exitosamente:\n{self.output_path}"
            ))
            
        except Exception as e:
            self.after(100, lambda: messagebox.showerror(
                "Error",
                f"Error durante la conversión:\n{str(e)}"
            ))
            self.update_progress_av(0, "Error en la conversión")
        
        finally:
            self.after(100, lambda: self.convert_av_button.configure(state="normal"))
    
    def update_progress_av(self, value, status_text):
        """Actualizar barra de progreso y estado de Audio→Video"""
        self.after(0, lambda: self.progress_bar_av.set(value))
        
        # Actualizar porcentaje
        percent = int(value * 100)
        self.after(0, lambda: self.progress_percent_av.configure(text=f"{percent}%"))
        
        if value == 1.0:
            color = "#28A745"
        elif "Error" in status_text:
            color = "#DC3545"
        else:
            color = "orange"
        
        self.after(0, lambda: self.status_label_av.configure(
            text=status_text,
            text_color=color
        ))
    
    # ==================== FUNCIONES PARA VIDEO → AUDIO ====================
    
    def select_video(self):
        """Seleccionar archivo de video"""
        filetypes = (
            ('Archivos de Video', '*.mp4 *.avi *.mov *.mkv *.flv *.wmv *.webm'),
            ('Todos los archivos', '*.*')
        )
        
        filename = filedialog.askopenfilename(
            title='Selecciona un archivo de video',
            filetypes=filetypes
        )
        
        if filename:
            self.video_path = filename
            self.video_label_info.configure(
                text=f"✓ {os.path.basename(filename)}",
                text_color="#28A745"
            )
    
    def convert_video_to_audio(self):
        """Convertir video a audio"""
        if not self.video_path:
            messagebox.showerror("Error", "Por favor, selecciona un archivo de video primero")
            return
        
        # Obtener formato seleccionado
        audio_format = self.audio_format.get()
        
        # Seleccionar ubicación de guardado
        output_file = filedialog.asksaveasfilename(
            defaultextension=f".{audio_format}",
            filetypes=[
                (f"Audio {audio_format.upper()}", f"*.{audio_format}"),
                ("Todos los archivos", "*.*")
            ],
            title="Guardar audio como"
        )
        
        if not output_file:
            return
        
        self.output_path = output_file
        
        # Deshabilitar botón de conversión
        self.convert_va_button.configure(state="disabled")
        self.status_label_va.configure(text="Extrayendo audio...", text_color="orange")
        self.progress_bar_va.set(0)
        self.progress_percent_va.configure(text="0%")
        
        # Ejecutar conversión en un hilo separado
        thread = threading.Thread(target=self.perform_video_to_audio_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_video_to_audio_conversion(self):
        """Realizar la conversión de video a audio en segundo plano"""
        print("\n" + "="*50)
        print("INICIANDO EXTRACCION DE AUDIO")
        print("="*50)
        
        try:
            print(f"Video path: {self.video_path}")
            print(f"Output path: {self.output_path}")
            
            # Actualizar progreso
            self.update_progress_va(0.2, "Cargando video...")
            print("Cargando video...")
            
            # Cargar video
            video_clip = VideoFileClip(self.video_path)
            print(f"[OK] Video cargado. Duracion: {video_clip.duration}s")
            
            self.update_progress_va(0.4, "Extrayendo audio...")
            print("Extrayendo audio...")
            
            # Extraer audio
            audio_clip = video_clip.audio
            print(f"Audio clip: {audio_clip}")
            
            if audio_clip is None:
                print("[ERROR] El video no contiene pista de audio")
                raise Exception("El video no contiene pista de audio")
            
            print(f"[OK] Audio extraido. Duracion: {audio_clip.duration}s")
            
            self.update_progress_va(0.6, "Guardando audio...")
            print(f"Guardando audio en: {self.output_path}")
            print("\n[INFO] Procesando audio - Barra de progreso en consola:")
            
            # Guardar audio con progreso visible en GUI
            def audio_progress_callback(current, total):
                if total > 0:
                    progress = 0.6 + (current / total) * 0.34
                    percent = int((current / total) * 100)
                    self.update_progress_va(progress, f"Guardando audio... {percent}%")
            
            audio_clip.write_audiofile(self.output_path)
            
            print("\n[OK] Audio guardado exitosamente")
            
            self.update_progress_va(0.95, "Finalizando...")
            
            # Cerrar clips
            audio_clip.close()
            video_clip.close()
            print("[OK] Clips cerrados")
            
            self.update_progress_va(1.0, "¡Extracción completada!")
            print("="*50)
            print("EXTRACCION COMPLETADA EXITOSAMENTE")
            print("="*50 + "\n")
            
            # Mostrar mensaje de éxito
            self.after(100, lambda: messagebox.showinfo(
                "Éxito",
                f"Audio extraído exitosamente:\n{self.output_path}"
            ))
            
        except Exception as e:
            error_msg = str(e)
            error_trace = traceback.format_exc()
            
            print("="*50)
            print("[ERROR] ERROR EN LA EXTRACCION")
            print("="*50)
            print(f"Error: {error_msg}")
            print(f"Traceback:\n{error_trace}")
            print("="*50 + "\n")
            
            self.after(100, lambda: messagebox.showerror(
                "Error",
                f"Error durante la extracción:\n{error_msg}\n\nRevisa la consola para más detalles."
            ))
            self.update_progress_va(0, "Error en la extracción")
        
        finally:
            self.after(100, lambda: self.convert_va_button.configure(state="normal"))
    
    def update_progress_va(self, value, status_text):
        """Actualizar barra de progreso y estado de Video→Audio"""
        self.after(0, lambda: self.progress_bar_va.set(value))
        
        # Actualizar porcentaje
        percent = int(value * 100)
        self.after(0, lambda: self.progress_percent_va.configure(text=f"{percent}%"))
        
        if value == 1.0:
            color = "#28A745"
        elif "Error" in status_text:
            color = "#DC3545"
        else:
            color = "orange"
        
        self.after(0, lambda: self.status_label_va.configure(
            text=status_text,
            text_color=color
        ))

if __name__ == "__main__":
    app = MediaConverterApp()
    app.mainloop()
