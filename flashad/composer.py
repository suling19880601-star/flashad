"""FFmpeg wrapper for compiling frame sequences into video."""

import subprocess, os, tempfile, shutil


def _find_ffmpeg() -> str:
    """Find ffmpeg binary, checking common locations."""
    # First try PATH
    found = shutil.which("ffmpeg")
    if found:
        return found

    # Common Windows locations
    candidates = [
        os.path.expanduser("~/bin/ffmpeg.exe"),
        r"C:\ffmpeg\bin\ffmpeg.exe",
        r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c

    return "ffmpeg"  # fallback


class Composer:
    """Encodes frame sequences to MP4 and concatenates them."""

    def __init__(self, fps: int = 30, crf: int = 20, preset: str = "fast"):
        self.fps = fps
        self.crf = crf
        self.preset = preset
        self.ffmpeg = _find_ffmpeg()

    def encode_sequence(
        self, frame_pattern: str, output: str, start_number: int = 0
    ) -> bool:
        """
        Encode a PNG sequence to MP4.

        Args:
            frame_pattern: e.g. 'temp/frames/scene1/scene1_%04d.png'
            output: e.g. 'temp/scene1.mp4'
        """
        cmd = [
            self.ffmpeg, "-y",
            "-framerate", str(self.fps),
            "-start_number", str(start_number),
            "-i", frame_pattern,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-preset", self.preset,
            "-crf", str(self.crf),
            "-r", str(self.fps),
            "-loglevel", "error",
            output,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg error: {result.stderr}")
        return result.returncode == 0

    def concat(self, clips: list, output: str) -> bool:
        """
        Concatenate multiple MP4 files into one.

        Args:
            clips: list of paths to MP4 files
            output: final output path
        """
        if len(clips) == 1:
            import shutil
            shutil.copy2(clips[0], output)
            return True

        # Write concat file list
        fd, list_path = tempfile.mkstemp(suffix=".txt", prefix="flashad_")
        os.close(fd)
        with open(list_path, "w") as f:
            for clip in clips:
                # FFmpeg concat needs paths relative to list file or absolute
                abs_path = os.path.abspath(clip).replace("\\", "/")
                f.write(f"file '{abs_path}'\n")

        cmd = [
            self.ffmpeg, "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", list_path,
            "-c", "copy",
            "-loglevel", "error",
            output,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        os.unlink(list_path)

        if result.returncode != 0:
            print(f"FFmpeg concat error: {result.stderr}")
        return result.returncode == 0

    def add_audio(self, video: str, audio: str, output: str) -> bool:
        """Mix audio track into video."""
        cmd = [
            self.ffmpeg, "-y",
            "-i", video,
            "-i", audio,
            "-c:v", "copy",
            "-c:a", "aac",
            "-shortest",
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-loglevel", "error",
            output,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg audio error: {result.stderr}")
        return result.returncode == 0
