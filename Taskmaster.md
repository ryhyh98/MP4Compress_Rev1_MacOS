**Task Master: MP4 Video Compressor Utility**

This document outlines the development tasks for the MP4 Video Compressor Utility, derived from the Product Requirements Document (PRD).

**Phase 1: Core Functionality & Basic CLI**

*   [x] Task 1.1: `ffmpeg` Installation Check
*   [x] Task 1.2: Basic Python Script Setup (`mp4_compressor.py`)
*   [x] Task 1.3: `ffmpeg` Command Execution
*   [x] Task 1.4: Error Handling (Initial)
*   [x] Task 1.5: Default Output Naming

**Phase 2: Enhancements & User Experience**

*   [x] Task 2.1: Optional CRF Value Argument
*   [x] Task 2.2: Progress Indicator
*   [x] Task 2.3: Comprehensive Error Handling

**Phase 3: Documentation & Maintenance**

*   [x] Task 3.1: `README.md` Creation & Update
*   [x] Task 3.2: Code Comments & Readability
*   [x] Task 3.3: Testing (Manual)

**Phase 4: GUI Development**

*   [x] Task 4.1: Refactor `mp4_compressor.py` for GUI Integration
*   [x] Task 4.2: Create `mp4_compressor_gui.py`
*   [x] Task 4.3: Add Footer Text to GUI
*   [x] Task 4.4: Improve GUI Layout

**Phase 5: YouTube Integration**

*   [x] Task 5.1: Install `yt-dlp` dependency.
*   [x] Task 5.2: Implement `download_youtube_video` function in the core script.
*   [x] Task 5.3: Add YouTube URL input field and "Download" button to the GUI.
*   [x] Task 5.4: Integrate download function with the GUI, running in a separate thread.

**Phase 6: Cross-Platform Compatibility & Robustness**

*   [x] Task 6.1: Fix macOS-specific `creationflags` bug causing input fields to be disabled.
*   [x] Task 6.2: Implement right-click context menus (Cut, Copy, Paste) for all `Entry` widgets to improve macOS usability.
*   [x] Task 6.3: Guide user through Homebrew and `ffmpeg` installation on macOS.
*   [x] Task 6.4: Resolve Python SSL certificate verification failure on macOS by running `Install Certificates.command`.
*   [x] Task 6.5: Implement dynamic, cross-platform path detection for `ffmpeg` and `ffprobe` to ensure functionality on both macOS and Windows.

**Phase 7: UX Polish**

*   [x] Task 7.1: Improve compression speed by changing `ffmpeg` preset from `faster` to `veryfast`.
*   [x] Task 7.2: Replace the progress/error message `Label` with a `Text` widget to allow users to select and copy logs.
*   [x] Task 7.3: Add context menu to the new `Text` widget.

**Phase 8: Final UI & Documentation**

*   [x] Task 8.1: Implement visual progress bar for operations.
*   [x] Task 8.2: Add dynamic status colors (green/red) for feedback.
*   [x] Task 8.3: Disable buttons during active processes to improve stability.
*   [x] Task 8.4: Update all project documentation (`README.md`, `PRD.md`, `Taskmaster.md`, `Gemini.md`).

**Phase 9: Build & Distribution**

*   [x] Task 9.1: Install `pyinstaller`.
*   [x] Task 9.2: Create and configure `.spec` file for robust builds.
*   [x] Task 9.3: Build the final standalone executable for macOS.
*   [x] Task 9.4: Provide detailed instructions for building the executable on Windows.