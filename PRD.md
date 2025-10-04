**Product Requirements Document: MP4 Compressor & YouTube Downloader**

**1. Introduction**
This document outlines the requirements for a cross-platform desktop utility designed to download videos from YouTube and reduce the file size of local video files using H.265/HEVC compression.

**2. Goals**
*   To significantly reduce the file size of local video files.
*   To download videos from YouTube for local use and compression.
*   To maintain high visual and audio quality during compression.
*   To provide an intuitive and user-friendly graphical user interface (GUI).
*   To be efficient in terms of processing time.
*   To ensure cross-platform compatibility (macOS and Windows).

**3. Target Audience**
*   Users who need to reduce the storage footprint of their video collection.
*   Users who want to download videos from YouTube and compress them for sharing or storage.
*   Users who need to share videos more easily over networks with bandwidth constraints.

**4. Features**

**4.1 Core Compression Functionality**
*   **Input:** Accept a single video file (MP4, MKV, MOV, AVI) or a folder for batch processing.
*   **Output:** Produce a new, compressed MP4 video file.
*   **Quality Preservation:** Utilize H.265/HEVC with an adjustable Constant Rate Factor (CRF) to balance quality and file size.
*   **Performance:** Use a `veryfast` preset to ensure speedy compression.
*   **Audio Compression:** Re-encode audio to a standard 128kbps AAC bitrate.

**4.2 YouTube Downloader**
*   **URL Input:** Accept a YouTube video URL.
*   **Downloading:** Download the specified video using `yt-dlp`.
*   **Format Selection:** Automatically select the best available MP4 video and audio streams and merge them.
*   **Seamless Workflow:** Automatically populate the "Input File" field with the path of the downloaded video, making it ready for immediate compression.

**4.3 User Interface (GUI)**
*   **Unified Interface:** Provide controls for both YouTube downloading and local file compression in a single window.
*   **Input Specification:** Allow users to specify a YouTube URL, a local video file, or a folder for batch processing.
*   **CRF Value Adjustment:** Allow users to specify a CRF value via a slider.
*   **Visual Progress Indicator:**
    *   Display real-time progress for both downloading and compression via a visual progress bar.
    *   Show a text-based status message that changes color to indicate the result (green for success, red for failure).
*   **UI Stability:** Automatically disable action buttons during processing to prevent conflicting operations.
*   **Selectable Logs:** Show detailed output from `yt-dlp` and `ffmpeg` in a selectable, copy-able text box with a scrollbar.
*   **Native Context Menus:** Provide right-click context menus (Cut/Copy/Paste/Select All) on all text input fields for better usability, especially on macOS.

**4.4 Technical Requirements**
*   **Dependencies:** Requires `ffmpeg` and `yt-dlp` to be installed and accessible.
*   **Programming Language:** Python 3.
*   **Libraries:** `tkinter`, `ttk`.
*   **Cross-Platform:** Designed to run on Windows and macOS. Includes logic to dynamically find executables in different environments.

**5. Non-Functional Requirements**
*   **Performance:** Compression time is optimized for speed.
*   **Reliability:** The utility should reliably produce valid, playable MP4 files and handle errors gracefully.
*   **Usability:** The GUI is intuitive, with a logical layout and native-feeling interactions.