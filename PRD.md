**Product Requirements Document: MP4 Video Compressor Utility**

**1. Introduction**
This document outlines the requirements for a utility program designed to reduce the file size of MP4 video files while preserving their perceived visual and audio quality.

**2. Goals**
*   To significantly reduce the file size of MP4 videos.
*   To maintain high visual and audio quality, ensuring the compressed video is visually indistinguishable or nearly indistinguishable from the original for typical viewing.
*   To provide a user-friendly command-line interface.
*   To be efficient in terms of processing time.

**3. Target Audience**
Users who need to reduce the storage footprint of their MP4 video collection, or who need to share MP4 videos more easily over networks with bandwidth constraints.

**4. Features**

**4.1 Core Compression Functionality**
*   **Input:** Accept a single MP4 video file as input.
*   **Output:** Produce a new MP4 video file with a reduced file size.
*   **Quality Preservation:** Utilize advanced video encoding techniques (e.g., H.265/HEVC with Constant Rate Factor (CRF) encoding) to achieve file size reduction while maintaining perceived quality.
*   **Audio Compression:** Re-encode audio to a suitable bitrate (e.g., 128kbps AAC) to contribute to file size reduction without significant loss of audio quality.

**4.2 User Interface (Command-Line)**
*   **Input File Specification:** Allow users to specify the path to the input MP4 file.
*   **Output File Specification:** Allow users to specify the path for the output compressed MP4 file. If not specified, a default naming convention (e.g., `original_filename_compressed.mp4`) will be used.
*   **CRF Value Adjustment (Optional):** Allow advanced users to optionally specify a custom CRF value to fine-tune the quality/size trade-off.
*   **Progress Indicator:** Display progress during the compression process (e.g., percentage complete, estimated time remaining). In the GUI, this is shown as a real-time percentage.
*   **Error Handling:** Provide clear and informative error messages for issues such as:
    *   Input file not found.
    *   Invalid input file format.
    *   Output file write errors.
    *   `ffmpeg` not found or execution errors.
    *   File path encoding issues for non-ASCII characters.

**4.3 Technical Requirements**
*   **Dependency:** Requires `ffmpeg` to be installed and accessible in the system's PATH.
*   **Programming Language:** Python.
*   **Libraries:** `subprocess` module for interacting with `ffmpeg`.
*   **Cross-Platform:** Designed to run on Windows, macOS, and Linux (where `ffmpeg` is available).

**5. Non-Functional Requirements**
*   **Performance:** Compression time should be reasonable for typical video lengths (e.g., a few minutes for a 10-minute 1080p video on a modern CPU).
*   **Reliability:** The utility should reliably produce valid, playable MP4 files.
*   **Usability:** The command-line interface should be intuitive and easy to use for its target audience.

**6. Future Considerations (Out of Scope for Initial Release)**
*   Batch processing of multiple files.
*   Graphical User Interface (GUI).
*   Advanced `ffmpeg` options (e.g., two-pass encoding, specific bitrate targets).
*   Support for other video formats.
