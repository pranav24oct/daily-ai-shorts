
import subprocess
from pathlib import Path

def create_video():
    audio = Path("output/voice.mp3")
    output = Path("output/final_short.mp4")

    if not audio.exists():
        raise FileNotFoundError("Voice audio is missing!")

    output.parent.mkdir(parents=True, exist_ok=True)

    command = [
        "ffmpeg", "-y",
        "-f", "lavfi",
        "-i", "color=c=0x080f24:s=1080x1920:r=30",
        "-i", str(audio),
        "-vf",
        "drawgrid=width=120:height=120:thickness=2:color=0x19365c@0.8,"
        "drawbox=x=80:y=180:w=920:h=8:color=0x00d9ff@0.9:t=fill,"
        "drawbox=x=80:y=1730:w=920:h=8:color=0x00d9ff@0.9:t=fill",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-shortest",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "128k",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(output)
    ]

    print("Creating technology-themed video...")
    subprocess.run(command, check=True)

    print("Video created:", output)

if __name__ == "__main__":
    create_video()
