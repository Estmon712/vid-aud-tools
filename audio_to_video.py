import customtkinter as ctk
from tkinter import filedialog, messagebox
try:
    from moviepy import AudioFileClip, ImageClip, ColorClip
except ImportError:
    from moviepy.editor import AudioFileClip, ImageClip, ColorClip
from PIL import Image, ImageTk
import os
import threading

class AudioToVideoConverter(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración de la ventana
        self.title("Convertidor de Audio a Video")
        self.geometry("700x600")
        self.resizable(False, False)
        
        # Tema
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Variables
        self.audio_path = None
        self.image_path = None
        self.output_path = None
        
        # Crear interfaz
        self.create_widgets()
        
    def create_widgets(self):
        # Título principal
        title_label = ctk.CTkLabel(
            self,
            text="🎵 Audio a Video 🎬",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Frame principal
        main_frame = ctk.CTkFrame(self, corner_radius=15)
        main_frame.pack(padx=30, pady=10, fill="both", expand=True)
        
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
        
        # Sección de Imagen (opcional)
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
        
        self.convert_button = ctk.CTkButton(
            main_frame,
            text="✨ Convertir a Video",
            command=self.convert_to_video,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color="#28A745",
            hover_color="#218838"
        )
        self.convert_button.pack(pady=10)
        
        # Barra de progreso
        self.progress_bar = ctk.CTkProgressBar(main_frame, width=400)
        self.progress_bar.pack(pady=10)
        self.progress_bar.set(0)
        
        # Label de estado
        self.status_label = ctk.CTkLabel(
            main_frame,
            text="Esperando...",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        self.status_label.pack(pady=5)
        
        # Footer
        footer_label = ctk.CTkLabel(
            self,
            text="Formatos soportados: MP3, WAV, OGG, FLAC | Imágenes: PNG, JPG, JPEG",
            font=ctk.CTkFont(size=10),
            text_color="gray50"
        )
        footer_label.pack(pady=10)
    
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
    
    def convert_to_video(self):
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
        self.convert_button.configure(state="disabled")
        self.status_label.configure(text="Convirtiendo...", text_color="orange")
        self.progress_bar.set(0)
        
        # Ejecutar conversión en un hilo separado
        thread = threading.Thread(target=self.perform_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_conversion(self):
        """Realizar la conversión en segundo plano"""
        try:
            # Actualizar progreso
            self.update_progress(0.2, "Cargando audio...")
            
            # Cargar audio
            audio_clip = AudioFileClip(self.audio_path)
            duration = audio_clip.duration
            
            self.update_progress(0.4, "Procesando imagen...")
            
            # Crear o cargar imagen
            if self.image_path:
                # Usar imagen proporcionada
                image_clip = ImageClip(self.image_path, duration=duration)
            else:
                # Crear clip de color negro
                image_clip = ColorClip(size=(1280, 720), color=(0, 0, 0), duration=duration)
            
            self.update_progress(0.6, "Combinando audio y video...")
            
            # Combinar audio con imagen
            video_clip = image_clip.set_audio(audio_clip)
            
            self.update_progress(0.8, "Guardando video...")
            
            # Guardar video
            video_clip.write_videofile(
                self.output_path,
                fps=24,
                codec='libx264',
                audio_codec='aac',
                verbose=False,
                logger=None
            )
            
            # Cerrar clips
            audio_clip.close()
            image_clip.close()
            video_clip.close()
            
            self.update_progress(1.0, "¡Conversión completada!")
            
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
            self.update_progress(0, "Error en la conversión")
        
        finally:
            # Rehabilitar botón
            self.after(100, lambda: self.convert_button.configure(state="normal"))
    
    def update_progress(self, value, status_text):
        """Actualizar barra de progreso y estado"""
        self.after(0, lambda: self.progress_bar.set(value))
        
        if value == 1.0:
            color = "#28A745"  # Verde
        elif "Error" in status_text:
            color = "#DC3545"  # Rojo
        else:
            color = "orange"
        
        self.after(0, lambda: self.status_label.configure(
            text=status_text,
            text_color=color
        ))

if __name__ == "__main__":
    app = AudioToVideoConverter()
    app.mainloop()
