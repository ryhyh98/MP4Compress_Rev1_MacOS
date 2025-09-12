import argparse
import os
import subprocess

def compress_video(input_file, output_file, crf_value, progress_callback=None):
    """
    Compresses an MP4 video using ffmpeg.
    Args:
        input_file (str): Path to the input MP4 video file.
        output_file (str): Path for the compressed output file.
        crf_value (int): Constant Rate Factor (CRF) value.
        progress_callback (callable, optional): A function to call with progress updates.
    Returns:
        bool: True if compression was successful, False otherwise.
    """
    if not os.path.exists(input_file):
        if progress_callback:
            progress_callback(f"Error: Input file '{input_file}' not found.")
        return False

    if output_file is None:
        base_name = os.path.basename(input_file)
        dir_name = os.path.dirname(input_file)
        output_file = os.path.join(dir_name, f"Compressed_{base_name}")

    if progress_callback:
        progress_callback(f"Compressing '{input_file}' to '{output_file}' with CRF {crf_value}...")

    # Construct the ffmpeg command for H.265 compression with CRF
    ffmpeg_command = [
        "ffmpeg",
        "-i", input_file,
        "-c:v", "libx265",
        "-crf", str(crf_value),
        "-preset", "medium",
        "-c:a", "aac",
        "-b:a", "128k",
        output_file,
        "-y",  # Overwrite output file if it exists
        "-progress", "pipe:1" # Pipe progress to stdout
    ]

    try:
        # Use Popen to capture output in real-time
        process = subprocess.Popen(ffmpeg_command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, creationflags=subprocess.CREATE_NO_WINDOW, encoding='utf-8', errors='ignore')

        if progress_callback:
            for line in process.stdout:
                progress_callback(line.strip())

        process.wait()

        if process.returncode == 0:
            if progress_callback:
                progress_callback(f"Compression successful! Output saved to '{output_file}'")
            return True
        else:
            if progress_callback:
                progress_callback(f"Error during compression (return code: {process.returncode})")
            return False

    except FileNotFoundError:
        if progress_callback:
            progress_callback("Error: ffmpeg not found. Please ensure ffmpeg is installed and in your system's PATH.")
        return False
    except Exception as e:
        if progress_callback:
            progress_callback(f"An unexpected error occurred: {e}")
        return False

def main():
    """Main function to parse arguments and initiate video compression."""
    parser = argparse.ArgumentParser(description="Compress MP4 video files while maintaining quality.")
    parser.add_argument("input_file", help="Path to the input MP4 video file.")
    parser.add_argument("output_file", nargs='?', help="Path for the compressed output file. If not provided, a default name will be used.")
    parser.add_argument("--crf", type=int, default=28, help="Constant Rate Factor (CRF) value. Lower values mean higher quality and larger file size. Recommended range for H.265 is typically 24-30. Default is 28.")

    args = parser.parse_args()

    compress_video(args.input_file, args.output_file, args.crf, print)


if __name__ == "__main__":
    main()