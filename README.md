# MP4 Compressor & YouTube Downloader

A cross-platform desktop utility to download videos from YouTube and/or compress local video files to a smaller size using the modern H.265 (HEVC) codec.

![GUI Screenshot](https://i.imgur.com/rG7i1OL.png)
*Caption: The main interface showing controls for YouTube downloads, file/folder selection, quality adjustment, and the progress/log area.*

## Features

*   **YouTube Downloader:** Simply paste a YouTube URL to download the best available MP4 version of the video.
*   **Efficient H.265 Compression:** Uses `ffmpeg` to significantly reduce file size while preserving high visual quality.
*   **Single or Batch Processing:** Compress a single video file or an entire folder of videos in one go.
*   **Wide Format Support:** Accepts most common video formats (e.g., `.mp4`, `.mkv`, `.mov`, `.avi`) as input.
*   **Adjustable Quality:** An intuitive slider lets you control the Constant Rate Factor (CRF) to balance file size and visual quality (lower CRF = higher quality).
*   **User-Friendly GUI:**
    *   Simple, all-in-one interface built with Tkinter.
    *   A visual progress bar shows the percentage complete for the current operation.
    *   The status label changes color (green for success, red for failure) for clear feedback.
    *   Buttons are disabled during processing to prevent errors.
    *   A detailed log output from `ffmpeg` and `yt-dlp` can be selected and copied for easy debugging.
*   **Cross-Platform:** Works on both macOS and Windows.

## Setup & Installation

This program requires **Python 3**, **FFmpeg**, and **yt-dlp**.

### 1. Install Python 3

*   Go to [python.org](https://python.org/downloads/) and install the latest version of Python.
*   **On Windows:** During installation, make sure to check the box that says **"Add Python to PATH"**.
*   **On macOS:** Python 3 is typically pre-installed. You can check by opening `Terminal` and typing `python3 --version`.

### 2. Install FFmpeg

`ffmpeg` is essential for video compression and for merging the video/audio from YouTube downloads.

*   **On macOS (Recommended: Homebrew):**
    1.  First, install Homebrew if you don't have it by running this in your Terminal:
        ```bash
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        ```
    2.  Then, install ffmpeg:
        ```bash
        brew install ffmpeg
        ```

*   **On Windows:**
    1.  Download a `ffmpeg` build, for example from [Gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (get the `ffmpeg-release-full.7z` file).
    2.  Extract the downloaded file (you may need 7-Zip).
    3.  Find the `bin` folder inside (it contains `ffmpeg.exe`).
    4.  Add the full path to this `bin` folder to your Windows System Environment Variables (PATH). Search for "Edit the system environment variables" in the Start Menu to find this setting.

### 3. Install Python Libraries

Open your terminal (or Command Prompt on Windows) and run the following command to install `yt-dlp`:

```bash
pip3 install yt-dlp
```

## How to Run

After completing the setup, navigate to the project directory in your terminal and run:

```bash
python3 mp4_compressor_gui.py
```

## How to Build a Standalone App

You can create a standalone executable (`.app` for macOS, `.exe` for Windows) so you don't have to run the Python script directly. This requires `pyinstaller`.

1.  **Install PyInstaller:**
    ```bash
    pip3 install pyinstaller
    ```

2.  **Run the Build Command:**
    In the project directory, run the following command. It uses the included `.spec` file which has all the correct settings for the build.
    ```bash
    pyinstaller mp4_compressor_gui.spec
    ```

3.  **Find the Application:**
    The final application will be created inside the `dist` folder.
    *   **Note:** You can only build the executable for your current operating system. To build for Windows, you must run these commands on a Windows machine, and vice-versa for macOS.