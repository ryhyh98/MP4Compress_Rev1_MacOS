# MP4 Video Compressor Utility

A utility to reduce the file size of MP4 videos while maintaining high visual and audio quality, available as both a command-line tool and a graphical user interface (GUI).

## Features

*   Compresses MP4 videos using the efficient H.265 (HEVC) codec.
*   Utilizes Constant Rate Factor (CRF) encoding for quality preservation.
*   Adjustable CRF value for fine-tuning quality vs. file size.
*   **Command-Line Interface (CLI):** Simple and scriptable.
*   **Graphical User Interface (GUI):** 
    *   User-friendly interface for easy operation.
    *   Displays real-time compression progress as a percentage.
*   Handles file paths with special characters (e.g., Korean, Japanese).
*   Includes "류용효컨셉맵연구소" branding in the GUI.

## Requirements

*   **Python 3.x** (for running the script directly)
*   **FFmpeg:** This utility relies on `ffmpeg` for video processing. Please ensure `ffmpeg` is installed on your system and accessible in your system's PATH.

    *   **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.
    *   **macOS:** `brew install ffmpeg` (using Homebrew).
    *   **Linux:** `sudo apt-get install ffmpeg` (Debian/Ubuntu) or `sudo dnf install ffmpeg` (Fedora).

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [repository_url_here]
    cd mp4-video-compressor
    ```
    *(Note: Replace `[repository_url_here]` with the actual URL once the project is set up in a repository.)*

2.  **No additional Python packages are required** beyond standard library modules for running the CLI. For the GUI, `tkinter` is used, which is typically included with Python.

## Usage

### Command-Line Interface (CLI)

```bash
python mp4_compressor.py <input_file.mp4> [output_file.mp4] [--crf <value>]
```

*   `<input_file.mp4>`: Path to the MP4 video file you want to compress.
*   `[output_file.mp4]`: (Optional) Path for the compressed output file. If not provided, a default name like `Compressed_input_file.mp4` will be used.
*   `--crf <value>`: (Optional) Specify a Constant Rate Factor value. Lower values mean higher quality and larger file size. Recommended range for H.265 is typically 24-30. Default is 28.

**CLI Examples:**

*   Compress `my_video.mp4` and save as `Compressed_my_video.mp4`:
    ```bash
    python mp4_compressor.py my_video.mp4
    ```
*   Compress `holiday.mp4` and save as `holiday_small.mp4` with a CRF of 26:
    ```bash
    python mp4_compressor.py holiday.mp4 holiday_small.mp4 --crf 26
    ```

### Graphical User Interface (GUI)

To run the GUI directly from the Python script:

```bash
python mp4_compressor_gui.py
```

Alternatively, you can use the standalone executable (Windows only, created using PyInstaller):

1.  **Generate the Executable:**
    If you wish to create a standalone executable, you will need `PyInstaller`. Install it via pip:
    ```bash
    pip install pyinstaller
    ```
    Then, navigate to the project directory in your terminal and run:
    ```bash
    pyinstaller mp4_compressor_gui.spec
    ```
    The executable (`mp4_compressor_gui.exe`) will be found in the `dist` folder within your project directory.

2.  **Run the Executable:**
    Simply double-click `mp4_compressor_gui.exe` in the `dist` folder, or run it from your terminal:
    ```bash
    ./dist/mp4_compressor_gui.exe
    ```
    (Adjust path as necessary for your OS)

## Development

*(This section is for developers contributing to the project.)*

## License

*(To be determined)*