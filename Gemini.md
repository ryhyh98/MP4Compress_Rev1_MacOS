# Gemini Development Log

This document logs the involvement of the Gemini AI assistant in the development of the MP4 Compressor & YouTube Downloader utility.

## Project Summary

The project started as a simple Python script for compressing MP4 files and evolved into a full-featured, cross-platform GUI application with the following capabilities:

*   YouTube video downloading.
*   Local video file compression (single or batch).
*   Adjustable quality settings.
*   An intuitive graphical user interface built with Tkinter.
*   Standalone executables for macOS and Windows.

## Development Journey

Gemini's role was to act as an interactive developer, taking high-level user requests and translating them into functional code, debugging issues, and managing the project's documentation.

### Key Development Phases & Challenges:

1.  **Initial Code Analysis:** Gemini started by analyzing the existing `mp4_compressor.py` and `mp4_compressor_gui.py` scripts to understand the project's baseline.

2.  **YouTube Downloader Implementation:**
    *   The user requested the addition of a YouTube download feature.
    *   Gemini chose `yt-dlp` as the core dependency and added the necessary download logic to the backend and new UI elements to the frontend.

3.  **Cross-Platform Debugging (macOS):** This was the most challenging phase. The user encountered several issues running the application on macOS.
    *   **Input Field Bug:** Users were unable to type or paste into input fields. The root cause was identified: the user was trying to use a right-click context menu, which is not standard on Tkinter widgets on macOS.
    *   **Solution:** Gemini implemented a custom right-click context menu for all `Entry` and `Text` widgets.
    *   **SSL Certificate Error:** `yt-dlp` failed due to an `SSL: CERTIFICATE_VERIFY_FAILED` error. Gemini identified this as a common Python issue on macOS and resolved it by running the `Install Certificates.command` script included with the Python installation.

4.  **Dependency Management (ffmpeg):**
    *   The application failed consistently because `ffmpeg` could not be found.
    *   **Solution:** Gemini refactored the code to dynamically detect the operating system (`platform.system()`) and use the correct hardcoded path for `ffmpeg` and `ffprobe` on macOS, while assuming it's in the PATH for other systems.

5.  **Performance & UX Polish:**
    *   **Compression Speed:** The user noted that compression was slow. Gemini changed the `ffmpeg` preset from `faster` to `veryfast`.
    *   **Copyable Logs:** The user requested the ability to copy error messages. Gemini replaced the `tk.Label` for log display with a read-only `tk.Text` widget with a scrollbar and a copy-enabled context menu.

6.  **Final UI Enhancements & Documentation:**
    *   **Progress Bar:** Added a `ttk.Progressbar` to provide clear, visual feedback during downloads and compressions.
    *   **Status Indicators:** Implemented dynamic color changes for the status label (green for success, red for failure) to make the outcome of operations immediately obvious.
    *   **UI Stability:** Added logic to disable buttons during active processes, preventing users from starting conflicting operations.
    *   **Final Documentation:** Updated all project Markdown files (`README.md`, `PRD.md`, `Taskmaster.md`, `Gemini.md`) to reflect the final, completed state of the application.

7.  **Build & Distribution:**
    *   Gemini installed `pyinstaller` and created a `.spec` file to correctly bundle the application.
    *   It was explained that cross-platform builds are not possible from a single OS.
    *   Detailed instructions were provided for the user to build the macOS and Windows executables on their own.