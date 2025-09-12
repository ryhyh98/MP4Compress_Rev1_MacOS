import tkinter as tk
from tkinter import filedialog, messagebox
import os
import threading
import sys
import re
import subprocess

# Assuming mp4_compressor.py is in the same directory
# Add the directory of mp4_compressor.py to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mp4_compressor import compress_video

class MP4CompressorGUI:
    def __init__(self, master):
        self.master = master
        master.title("MP4 Compressor")

        self.input_file_path = tk.StringVar()
        self.output_file_path = tk.StringVar()
        self.crf_value = tk.IntVar(value=28) # Default CRF
        self.status_message = tk.StringVar()
        self.progress_text = tk.StringVar()
        self.total_duration_seconds = 0

        # Input File
        tk.Label(master, text="Input MP4 File:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        tk.Entry(master, textvariable=self.input_file_path, width=50).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(master, text="Browse...", command=self.browse_input_file).grid(row=0, column=2, padx=5, pady=5)

        # Output File
        tk.Label(master, text="Output MP4 File:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        tk.Entry(master, textvariable=self.output_file_path, width=50).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(master, text="Browse...", command=self.browse_output_file).grid(row=1, column=2, padx=5, pady=5)

        # CRF Value
        tk.Label(master, text="CRF Value (24-30 recommended):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        tk.Scale(master, from_=18, to=35, orient=tk.HORIZONTAL, variable=self.crf_value, length=200).grid(row=2, column=1, sticky="w", padx=5, pady=5)
        tk.Label(master, text="Lower = Higher Quality, Larger File").grid(row=2, column=2, sticky="w", padx=5, pady=5)

        # Compress Button
        tk.Button(master, text="Compress Video", command=self.start_compression_thread).grid(row=3, column=0, columnspan=3, pady=10)

        # Status Message
        tk.Label(master, textvariable=self.status_message, fg="blue").grid(row=4, column=0, columnspan=3, sticky="w", padx=5, pady=5)

        # Progress Text (for ffmpeg output)
        tk.Label(master, text="FFmpeg Output:").grid(row=5, column=0, sticky="w", padx=5, pady=5)
        self.progress_label = tk.Label(master, textvariable=self.progress_text, wraplength=400, justify=tk.LEFT, anchor="nw", font=("Courier New", 8))
        self.progress_label.grid(row=6, column=0, columnspan=3, sticky="nsew", padx=5, pady=5)
        master.grid_rowconfigure(6, weight=1)
        master.grid_columnconfigure(1, weight=1)

        # Footer Label
        tk.Label(master, text="류용효컨셉맵연구소", fg="black", font=("Arial", 10, "bold")).grid(row=7, column=0, columnspan=3, sticky="se", padx=5, pady=5)

    def browse_input_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("MP4 files", "*.mp4")])
        if file_path:
            self.input_file_path.set(file_path)
            base, ext = os.path.splitext(os.path.basename(file_path))
            dir_name = os.path.dirname(file_path)
            self.output_file_path.set(os.path.join(dir_name, f"Compressed_{base}{ext}"))
            self.get_video_duration(file_path)

    def browse_output_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("MP4 files", "*.mp4")])
        if file_path:
            self.output_file_path.set(file_path)

    def get_video_duration(self, file_path):
        try:
            command = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", file_path]
            result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            self.total_duration_seconds = float(result.stdout)
        except (ValueError, FileNotFoundError):
            self.total_duration_seconds = 0

    def update_progress(self, message):
        current_text = self.progress_text.get()
        self.progress_text.set(current_text + message + "\n")
        self.progress_label.update_idletasks()

        if self.total_duration_seconds > 0:
            match = re.search(r"out_time_ms=(\d+)", message)
            if match:
                elapsed_ms = int(match.group(1))
                progress_percent = (elapsed_ms / (self.total_duration_seconds * 1000000)) * 100
                self.status_message.set(f"Compression in progress... {progress_percent:.2f}%")

    def start_compression_thread(self):
        input_file = self.input_file_path.get()
        output_file = self.output_file_path.get()
        crf = self.crf_value.get()

        if not input_file or not os.path.exists(input_file):
            messagebox.showerror("Error", "Please select a valid input MP4 file.")
            return
        if not output_file:
            messagebox.showerror("Error", "Please select an output MP4 file.")
            return

        self.status_message.set("Compression in progress...")
        self.progress_text.set("")
        self.master.update_idletasks()

        compression_thread = threading.Thread(target=self._run_compression, args=(input_file, output_file, crf))
        compression_thread.start()

    def _run_compression(self, input_file, output_file, crf):
        success = compress_video(input_file, output_file, crf, self.update_progress)
        if success:
            self.status_message.set("Compression completed successfully!")
            messagebox.showinfo("Success", "Video compressed successfully!")
        else:
            self.status_message.set("Compression failed. Check FFmpeg Output for details.")
            messagebox.showerror("Error", "Video compression failed.")

if __name__ == "__main__":
    root = tk.Tk()
    app = MP4CompressorGUI(root)
    root.mainloop()