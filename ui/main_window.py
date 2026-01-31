# Tinter UI layout only (NO logic)

import tkinter as tk
from tkinter import filedialog, messagebox
from core.controller import AppController

class MainWindow:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Media Composer v0.1")
        self.root.geometry("420x320")

        self.audio_path = ""
        self.image_path = ""
        self.output_dir = ""

        self.status_label = tk.Label(self.root, text="Idle")
        self.status_label.pack(pady=5)

        self._build_u()

    def _build_u(self):
        tk.Button(self.root, text="Select Audio", command=self.select_audio).pack(pady=8)
        tk.Button(self.root, text="Select Image", command=self.select_image).pack(pady=8)
        tk.Button(self.root, text="Select Output Folder", command=self.select_output).pack(pady=8)
        tk.Button(self.root, text="Generate Video", command=self.generate).pack(pady=20)

    def select_audio(self):
        self.audio_path = filedialog.askopenfilename()
    
    def select_image(self):
        self.image_path = filedialog.askopenfilename()
    
    def select_output(self):
        self.output_dir = filedialog.askdirectory()
    
    def generate(self):
        if not self.audio_path or not self.image_path or not self.output_dir:
            messagebox.showerror("Error", "Please select audio, image, and output folder")
            return

        self.status_label.config(text="Processing...")
        self.root.update_idletasks()

        try:
            output = AppController.generate_video(
                self.audio_path,
                self.image_path,
                self.output_dir
            )
            self.status_label.config(text="Done")
            messagebox.showinfo("Success", f"Video created:\n{output}")
        except Exception as e:
            self.status_label.config(text="Error")
            messagebox.showerror("Error", str(e))

    def run(self) :
        self.root.mainloop()