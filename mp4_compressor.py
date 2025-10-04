import argparse
import os
import subprocess
import platform

def get_ffmpeg_path():
    if platform.system() == "Darwin":
        # macOS
        return "/opt/homebrew/bin/ffmpeg"
    # Assume ffmpeg is in PATH on Windows/Linux
    return "ffmpeg"

def download_youtube_video(url, output_dir, progress_callback=None):
    """
    Downloads a video from YouTube using yt-dlp.
    Args:
        url (str): The YouTube video URL.
        output_dir (str): The directory to save the downloaded file.
        progress_callback (callable, optional): A function to call with progress updates.
    Returns:
        str: The path to the downloaded file, or None if download failed.
    """
    if progress_callback:
        progress_callback(f"Starting download from {url}...")

    output_template = os.path.join(output_dir, "%(title)s.%(ext)s")

    # Construct the yt-dlp command
    ffmpeg_path = get_ffmpeg_path()
    yt_dlp_command = [
        "yt-dlp",
        "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "--merge-output-format", "mp4",
        "--ffmpeg-location", os.path.dirname(ffmpeg_path) or ".",
        "-o", output_template,
        url,
        "--progress"
    ]

    try:
        process = subprocess.Popen(yt_dlp_command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, encoding='utf-8', errors='ignore')

        downloaded_file_path = None
        for line in process.stdout:
            if progress_callback:
                progress_callback(line.strip())
            
            # Try to extract the destination file path from yt-dlp's output
            if "[download] Destination:" in line:
                downloaded_file_path = line.split("Destination:")[1].strip()
            elif "[Merger] Merging formats into" in line:
                 downloaded_file_path = line.split("into ")[1].strip().replace("\"", "")


        process.wait()

        if process.returncode == 0:
            if progress_callback:
                progress_callback(f"Download successful!")
            
            # yt-dlp might not give a clean path, so we find the newest file
            if downloaded_file_path and os.path.exists(downloaded_file_path):
                 return downloaded_file_path
            else: # Fallback: find the newest mp4 file in the directory
                list_of_files = [os.path.join(output_dir, f) for f in os.listdir(output_dir) if f.endswith('.mp4')]
                if not list_of_files:
                    if progress_callback:
                        progress_callback("Error: Could not find the downloaded file.")
                    return None
                latest_file = max(list_of_files, key=os.path.getctime)
                return latest_file

        else:
            if progress_callback:
                progress_callback(f"Error during download (return code: {process.returncode})")
            return None

    except FileNotFoundError:
        if progress_callback:
            progress_callback("Error: yt-dlp not found. Please ensure it is installed and in your system's PATH.")
        return None
    except Exception as e:
        if progress_callback:
            progress_callback(f"An unexpected error occurred: {e}")
        return None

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
        get_ffmpeg_path(),
        "-i", input_file,
        "-c:v", "libx265",
        "-crf", str(crf_value),
        "-preset", "veryfast",
        "-c:a", "aac",
        "-b:a", "128k",
        output_file,
        "-y",  # Overwrite output file if it exists
        "-progress", "pipe:1" # Pipe progress to stdout
    ]

    try:
        # Use Popen to capture output in real-time
        process = subprocess.Popen(ffmpeg_command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, encoding='utf-8', errors='ignore')

        # Read output line-by-line in real-time
        if progress_callback:
            while True:
                line = process.stdout.readline()
                if not line:
                    break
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