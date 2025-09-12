**Task Master: MP4 Video Compressor Utility**

This document outlines the development tasks for the MP4 Video Compressor Utility, derived from the Product Requirements Document (PRD).

**Phase 1: Core Functionality & Basic CLI**

*   **[x] Task 1.1: `ffmpeg` Installation Check**
    *   Verify `ffmpeg` is installed and accessible in the system's PATH.
    *   Provide clear instructions if `ffmpeg` is not found.
*   **[x] Task 1.2: Basic Python Script Setup (`mp4_compressor.py`)**
    *   Create the main Python script file.
    *   Implement argument parsing for input and output file paths.
*   **[x] Task 1.3: `ffmpeg` Command Execution**
    *   Integrate `subprocess` to run `ffmpeg` commands.
    *   Implement the core compression logic using H.265 (libx265), CRF (default 28), `medium` preset, and AAC audio (128kbps).
*   **[x] Task 1.4: Error Handling (Initial)**
    *   Handle cases where input file does not exist. 
    *   Handle `ffmpeg` execution errors.
*   **[x] Task 1.5: Default Output Naming**
    *   Implement logic for generating a default output filename (e.g., `original_filename_compressed.mp4`) if not specified by the user.

**Phase 2: Enhancements & User Experience**

*   **[x] Task 2.1: Optional CRF Value Argument**
    *   Add an optional command-line argument for users to specify a custom CRF value.
*   **[x] Task 2.2: Progress Indicator**
    *   Implement a mechanism to display compression progress (e.g., using `ffmpeg`'s progress output or a simple spinner).
*   **[x] Task 2.3: Comprehensive Error Handling**
    *   Refine error messages for clarity and user guidance.
    *   Handle invalid input file formats.
    *   Handle output file write permissions.

**Phase 3: Documentation & Maintenance**

*   **[x] Task 3.1: `README.md` Creation & Update**
    *   Create `README.md` with project overview, setup instructions, and usage examples.
    *   Keep `README.md` updated with new features and changes.
*   **[x] Task 3.2: Code Comments & Readability**
    *   Add necessary comments to the Python script for clarity.
    *   Ensure code adheres to Python best practices (PEP 8).
*   **[x] Task 3.3: Testing (Manual)**
    *   Perform manual testing with various MP4 files to verify compression and quality. (Completed by user)

**Phase 4: GUI Development & Executable**

*   **[x] Task 4.1: Refactor `mp4_compressor.py` for GUI Integration**
    *   Create `compress_video` function.
    *   Modify `main` to call `compress_video`.
*   **[x] Task 4.2: Create `mp4_compressor_gui.py`**
    *   Implement Tkinter UI with input/output fields, CRF slider, and buttons.
    *   Integrate `compress_video` with progress callback.
*   **[x] Task 4.3: Generate Executable with PyInstaller**
    *   Install PyInstaller.
    *   Run PyInstaller with `--onefile`, `--windowed`, and `--add-data` for dependencies.
*   **[x] Task 4.4: Add Footer Text to GUI**
    *   Add "류용효컨셉맵연구소" to the bottom right of the GUI.

**Phase 5: GUI Enhancements & Bug Fixes**

*   **[x] Task 5.1: Add Progress Percentage to GUI**
    *   Modified `mp4_compressor.py` to stream ffmpeg output.
    *   Modified `mp4_compressor_gui.py` to parse ffmpeg output and display progress percentage.
*   **[x] Task 5.2: Fix Encoding Issue for Special Characters**
    *   Fixed a `UnicodeDecodeError` when handling file paths with non-ASCII characters by specifying UTF-8 encoding.
*   **[x] Task 5.3: Update Documentation**
    *   Updated `README.md`, `PRD.md`, and `Taskmaster.md` to reflect the latest changes.
