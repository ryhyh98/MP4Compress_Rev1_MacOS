import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import threading
import sys
import re
import subprocess
import platform

# Assuming mp4_compressor.py is in the same directory
# Add the directory of mp4_compressor.py to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mp4_compressor import compress_video, download_youtube_video

def get_ffprobe_path():
    if platform.system() == "Darwin":
        # macOS
        return "/opt/homebrew/bin/ffprobe"
    # Assume ffprobe is in PATH on Windows/Linux
    return "ffprobe"

class MP4CompressorGUI:
    def __init__(self, master):
        self.master = master
        master.title("MP4 Compressor & YouTube Downloader")

        self.youtube_url = tk.StringVar()
        self.input_file_path = tk.StringVar()
        self.output_file_path = tk.StringVar()
        self.crf_value = tk.IntVar(value=28) # Default CRF
        self.status_message = tk.StringVar()
        self.total_duration_seconds = 0
        self.is_batch_mode = False
        self.active_buttons = []

        # --- UI Elements ---

        # YouTube Downloader
        tk.Label(master, text="YouTube URL:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.youtube_entry = tk.Entry(master, textvariable=self.youtube_url, width=60)
        self.youtube_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.make_context_menu(self.youtube_entry)
        self.download_button = tk.Button(master, text="Download", command=self.start_download_thread)
        self.download_button.grid(row=0, column=2, padx=10, pady=5)
        self.active_buttons.append(self.download_button)

        # Separator
        ttk.Separator(master, orient='horizontal').grid(row=1, column=0, columnspan=3, sticky="ew", padx=10, pady=10)

        # Input File
        tk.Label(master, text="Input File/Folder:").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.input_entry = tk.Entry(master, textvariable=self.input_file_path, width=60)
        self.input_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
        self.make_context_menu(self.input_entry)

        button_frame = tk.Frame(master)
        button_frame.grid(row=2, column=2, sticky="w")
        self.browse_folder_button = tk.Button(button_frame, text="Browse Folder...", command=self.browse_input_folder)
        self.browse_folder_button.pack(side=tk.LEFT, padx=(10, 2))
        self.browse_file_button = tk.Button(button_frame, text="Browse File...", command=self.browse_input_file)
        self.browse_file_button.pack(side=tk.LEFT, padx=(2, 5))
        self.active_buttons.extend([self.browse_folder_button, self.browse_file_button])

        # Output File
        tk.Label(master, text="Output MP4 File:").grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.output_entry = tk.Entry(master, textvariable=self.output_file_path, width=60)
        self.output_entry.grid(row=3, column=1, padx=5, pady=5, sticky="ew")
        self.make_context_menu(self.output_entry)
        self.output_browse_button = tk.Button(master, text="Browse...", command=self.browse_output_file)
        self.output_browse_button.grid(row=3, column=2, padx=(10, 5), pady=5)
        self.active_buttons.append(self.output_browse_button)

        # CRF Value
        tk.Label(master, text="CRF Value (24-30):").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        tk.Scale(master, from_=18, to=35, orient=tk.HORIZONTAL, variable=self.crf_value, length=250).grid(row=4, column=1, sticky="w", padx=5, pady=5)
        tk.Label(master, text="Lower = Higher Quality").grid(row=4, column=2, sticky="w", padx=5, pady=5)

        # Compress Button
        self.compress_button = tk.Button(master, text="Compress Video(s)", command=self.start_compression_thread, font=("Arial", 12, "bold"))
        self.compress_button.grid(row=5, column=0, columnspan=3, pady=15, padx=10, sticky="ew")
        self.active_buttons.append(self.compress_button)

        # Status & Progress Bar
        self.status_label = tk.Label(master, textvariable=self.status_message, font=("Arial", 10))
        self.status_label.grid(row=6, column=0, columnspan=3, sticky="w", padx=10, pady=(5,0))
        
        self.progress_bar = ttk.Progressbar(master, orient="horizontal", length=300, mode="determinate")
        self.progress_bar.grid(row=7, column=0, columnspan=3, padx=10, pady=(5,10), sticky="ew")

        # Log Output
        tk.Label(master, text="Log Output:").grid(row=8, column=0, sticky="w", padx=10, pady=(10, 0))
        
        progress_frame = tk.Frame(master)
        progress_frame.grid(row=9, column=0, columnspan=3, sticky="nsew", padx=10, pady=5)
        progress_frame.grid_rowconfigure(0, weight=1)
        progress_frame.grid_columnconfigure(0, weight=1)

        self.progress_text_widget = tk.Text(progress_frame, wrap=tk.WORD, height=12, font=("Courier New", 9), state='disabled')
        self.progress_text_widget.grid(row=0, column=0, sticky="nsew")
        self.make_context_menu(self.progress_text_widget)

        scrollbar = tk.Scrollbar(progress_frame, command=self.progress_text_widget.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.progress_text_widget.config(yscrollcommand=scrollbar.set)

        master.grid_rowconfigure(9, weight=1)
        master.grid_columnconfigure(1, weight=1)

        # Footer Label
        tk.Label(master, text="류용효컨셉맵연구소", fg="grey", font=("Arial", 10)).grid(row=10, column=0, columnspan=3, sticky="se", padx=10, pady=5)

    def make_context_menu(self, widget):
        menu = tk.Menu(widget, tearoff=0)
        if isinstance(widget, (tk.Entry, tk.Text)):
            menu.add_command(label="Cut", command=lambda: widget.event_generate("<<Cut>>"), accelerator="Cmd+X")
            menu.add_command(label="Copy", command=lambda: widget.event_generate("<<Copy>>"), accelerator="Cmd+C")
            menu.add_command(label="Paste", command=lambda: widget.event_generate("<<Paste>>"), accelerator="Cmd+V")
            menu.add_separator()
            menu.add_command(label="Select all", command=lambda: widget.event_generate("<<SelectAll>>"), accelerator="Cmd+A")

        def show_menu(event):
            menu.tk_popup(event.x_root, event.y_root)

        widget.bind("<Button-2>", show_menu) # Right-click on macOS with some mice
        widget.bind("<Button-3>", show_menu) # Standard right-click
        widget.bind("<Control-Button-1>", show_menu) # Ctrl+Click on macOS

    def set_ui_state(self, enabled):
        """Enable or disable the main action buttons."""
        for btn in self.active_buttons:
            btn.config(state=tk.NORMAL if enabled else tk.DISABLED)

    def browse_input_file(self):
        self.is_batch_mode = False
        self.output_entry.config(state='normal')
        self.output_browse_button.config(state='normal')
        file_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4 *.mkv *.mov *.avi"), ("All files", "*.*")])
        if file_path:
            self.input_file_path.set(file_path)
            base, ext = os.path.splitext(os.path.basename(file_path))
            dir_name = os.path.dirname(file_path)
            self.output_file_path.set(os.path.join(dir_name, f"Compressed_{base}.mp4"))
            self.get_video_duration(file_path)

    def browse_input_folder(self):
        self.is_batch_mode = True
        folder_path = filedialog.askdirectory()
        if folder_path:
            self.input_file_path.set(folder_path)
            self.output_file_path.set("") # Output is determined automatically in batch mode
            self.output_entry.config(state='disabled')
            self.output_browse_button.config(state='disabled')

    def browse_output_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("MP4 files", "*.mp4")])
        if file_path:
            self.output_file_path.set(file_path)

    def get_video_duration(self, file_path):
        try:
            command = [get_ffprobe_path(), "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", file_path]
            result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            self.total_duration_seconds = float(result.stdout)
        except (ValueError, FileNotFoundError):
            self.total_duration_seconds = 0

    def update_progress(self, message):
        self.progress_text_widget.config(state='normal')
        self.progress_text_widget.insert(tk.END, message + "\n")
        self.progress_text_widget.see(tk.END)
        self.progress_text_widget.config(state='disabled')
        self.master.update_idletasks()

        progress_percent = 0
        yt_match = re.search(r"[download]\s+([\d\.]+)\%", message)
        if yt_match:
            progress_percent = float(yt_match.group(1))
            self.status_message.set("Downloading...")
        elif self.total_duration_seconds > 0:
            match = re.search(r"out_time_ms=(\d+)", message)
            if match:
                elapsed_ms = int(match.group(1))
                progress_percent = (elapsed_ms / (self.total_duration_seconds * 1000000)) * 100
        
        if progress_percent > 0:
            self.progress_bar['value'] = progress_percent

    def start_download_thread(self):
        url = self.youtube_url.get()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL.")
            return

        download_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
        os.makedirs(download_dir, exist_ok=True)

        self.set_ui_state(False)
        self.progress_bar['value'] = 0
        self.status_message.set("")
        self.status_label.config(fg="black")
        self.progress_text_widget.config(state='normal')
        self.progress_text_widget.delete("1.0", tk.END)
        self.progress_text_widget.config(state='disabled')
        self.master.update_idletasks()

        download_thread = threading.Thread(target=self._run_download, args=(url, download_dir))
        download_thread.start()

    def _run_download(self, url, download_dir):
        try:
            self.status_message.set("Download in progress...")
            self.total_duration_seconds = 0
            downloaded_file = download_youtube_video(url, download_dir, self.update_progress)

            if downloaded_file and os.path.exists(downloaded_file):
                self.progress_bar['value'] = 100
                self.status_message.set("Download completed successfully!")
                self.status_label.config(fg="green")
                messagebox.showinfo("Success", f"Video downloaded successfully!\nFile: {downloaded_file}")
                self.input_file_path.set(downloaded_file)
                base, ext = os.path.splitext(os.path.basename(downloaded_file))
                self.output_file_path.set(os.path.join(os.path.dirname(downloaded_file), f"Compressed_{base}.mp4"))
                self.get_video_duration(downloaded_file)
                self.is_batch_mode = False
                self.output_entry.config(state='normal')
                self.output_browse_button.config(state='normal')
            else:
                self.status_message.set("Download failed. Check Log for details.")
                self.status_label.config(fg="red")
                messagebox.showerror("Error", "Video download failed.")
        finally:
            self.set_ui_state(True)

    def start_compression_thread(self):
        input_path = self.input_file_path.get()
        if not input_path or not os.path.exists(input_path):
            messagebox.showerror("Error", "Please select a valid input file or folder.")
            return

        self.set_ui_state(False)
        self.progress_bar['value'] = 0
        self.status_message.set("")
        self.status_label.config(fg="black")
        self.progress_text_widget.config(state='normal')
        self.progress_text_widget.delete("1.0", tk.END)
        self.progress_text_widget.config(state='disabled')
        self.master.update_idletasks()

        crf = self.crf_value.get()
        compression_thread = threading.Thread(target=self._run_compression, args=(input_path, crf))
        compression_thread.start()

    def _run_compression(self, input_path, crf):
        try:
            if self.is_batch_mode:
                self._run_batch_compression(input_path, crf)
            else:
                output_file = self.output_file_path.get()
                if not output_file:
                    messagebox.showerror("Error", "Please select an output MP4 file.")
                    return
                self.status_message.set(f"Compressing: {os.path.basename(input_path)}")
                success = compress_video(input_path, output_file, crf, self.update_progress)
                if success:
                    self.progress_bar['value'] = 100
                    self.status_message.set("Compression completed successfully!")
                    self.status_label.config(fg="green")
                    messagebox.showinfo("Success", "Video compressed successfully!")
                else:
                    self.status_message.set("Compression failed. Check Log for details.")
                    self.status_label.config(fg="red")
                    messagebox.showerror("Error", "Video compression failed.")
        finally:
            self.set_ui_state(True)

    def _run_batch_compression(self, folder_path, crf):
        supported_exts = ['.mp4', '.mkv', '.mov', '.avi']
        files_to_compress = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if os.path.splitext(f)[1].lower() in supported_exts and "Compressed_" not in f]

        if not files_to_compress:
            messagebox.showinfo("Info", "No supported video files found in the selected folder.")
            return

        total_files = len(files_to_compress)
        for i, input_file in enumerate(files_to_compress):
            self.progress_bar['value'] = 0
            self.total_duration_seconds = 0
            self.get_video_duration(input_file)
            
            base, ext = os.path.splitext(os.path.basename(input_file))
            output_file = os.path.join(folder_path, f"Compressed_{base}.mp4")
            
            status = f"Compressing file {i+1} of {total_files}: {os.path.basename(input_file)}"
            self.status_message.set(status)
            self.status_label.config(fg="black")
            self.update_progress(f"--- ({i+1}/{total_files}) Starting {os.path.basename(input_file)} ---")

            success = compress_video(input_file, output_file, crf, self.update_progress)
            if success:
                self.progress_bar['value'] = 100
                self.update_progress(f"--- SUCCESS: {os.path.basename(input_file)} ---")
            else:
                self.status_message.set(f"Failed to compress {os.path.basename(input_file)}")
                self.status_label.config(fg="red")
                self.update_progress(f"--- FAILED: {os.path.basename(input_file)} ---")
                # Optional: stop batch on first failure
                # break 

        self.status_message.set(f"Batch compression finished. Processed {total_files} files.")
        self.status_label.config(fg="green")
        messagebox.showinfo("Success", f"Batch compression finished. Processed {total_files} files.")


if __name__ == "__main__":
    root = tk.Tk()
    app = MP4CompressorGUI(root)
    root.mainloop()