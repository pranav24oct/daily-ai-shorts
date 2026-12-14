

import os
import random
import subprocess
from pathlib import Path
import requests

WIDTH = 1080
HEIGHT = 1920

def download_background():
    api_key = os.getenv("PEXELS_API_KEY")

    if not api_key:
        raise ValueError("PEXELS_API_KEY is missing from GitHub Secrets.")

    headers = {"Authorization": api_key}

    response = requests.get(
        "https://api.pexels.com/videos/search",
        headers=headers,
        params={"query": "technology abstract", "per_page": 15},
        timeout=30
    )
    response.raise_for_status()

    videos = response.json().get("videos", [])

    if not videos:
        raise RuntimeError("No background videos found.")

    video = random.choice(videos)
    files = video.get("video_files", [])

    if not files:
        raise RuntimeError("No downloadable video files found.")

    # Choose a suitable MP4 file
    mp4_files = [
        f for f in files
        if f.get("file_type") == "video/mp4"
        and f.get("width", 0) >= 720
    ]

    if not mp4_files:
        mp4_files = [
            f for f in files
            if f.get("file_type") == "video/mp4"
        ]

    if not mp4_files:
        raise RuntimeError("No MP4 background available.")

    selected = max(
        mp4_files,
        key=lambda f: f.get("width", 0)
    )

    video_response = requests.get(
        selected["link"],
        timeout=60
    )
    video_response.raise_for_status()

    Path("output/background.mp4").write_bytes(
        video_response.content
    )

    print("Background downloaded.")

def create_video():
    audio = "output/voice.mp3"
    background = "output/background.mp4"
    output = "output/final_short.mp4"

    if not Path(audio).exists():
        raise FileNotFoundError("Voice audio is missing.")

    if not Path(background).exists():
        raise FileNotFoundError("Background video is missing.")

    command = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", background,
        "-i", audio,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-vf",
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,setsar=1",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        output
    ]

    subprocess.run(command, check=True)

    print(f"Video created successfully: {output}")

if __name__ == "__main__":
    download_background()
    create_video()
