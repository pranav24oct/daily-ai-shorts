
import subprocess
import re
from pathlib import Path

def get_audio_duration(audio):
    result = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(audio)
        ],
        capture_output=True,
        text=True,
        check=True
    )
    return float(result.stdout.strip())


def split_sentences(text):
    parts = re.split(r'(?<=[.!?])\s+|\n+', text.strip())
    return [p.strip() for p in parts if p.strip()]


def timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{secs:06.3f}".replace(".", ",")
    )


def create_subtitles(script, duration):
    sentences = split_sentences(script)

    if not sentences:
        raise ValueError("No sentences found in script.")

    # Allocate time according to sentence length
    weights = [max(len(s), 1) for s in sentences]
    total_weight = sum(weights)

    subtitle_file = Path("output/captions.srt")

    current_time = 0
    entries = []

    for index, (sentence, weight) in enumerate(
        zip(sentences, weights), start=1
    ):
        sentence_duration = duration * weight / total_weight

         start = max(0, current_time)
        end = current_time + sentence_duration

        entries.append(
            f"{index}\n"
            f"{timestamp(start)} --> {timestamp(end)}\n"
            f"{sentence}\n"
        )

        current_time = end

    subtitle_file.write_text(
        "\n".join(entries),
        encoding="utf-8"
    )

    if entries:
        print("Subtitle entries created:", len(entries))
        print("Subtitle file:", subtitle_file.resolve())

    return subtitle_file


def create_video():
    audio = Path("output/voice.mp3")
    script_file = Path("output/script.txt")
    output = Path("output/final_short.mp4")

    if not audio.exists() or not script_file.exists():
        raise FileNotFoundError("Script or voice audio is missing.")

    output.parent.mkdir(parents=True, exist_ok=True)

    script = script_file.read_text(encoding="utf-8")
    duration = get_audio_duration(audio)

    subtitles = create_subtitles(script, duration)

    subtitle_path = subtitles.resolve().as_posix()
    subtitle_path = subtitle_path.replace(":", r"\:")

    video_filter = (
        "drawgrid=width=120:height=120:thickness=2:"
        "color=0x19365c@0.8,"
        "drawbox=x=80:y=180:w=920:h=8:"
        "color=0x00d9ff@0.9:t=fill,"
        "drawbox=x=80:y=1730:w=920:h=8:"
        "color=0x00d9ff@0.9:t=fill,"
        f"subtitles='{subtitle_path}':"
        "force_style='FontName=DejaVu Sans,"
        "FontSize=20,Bold=1,"
        "PrimaryColour=&H00FFFFFF,"
        "OutlineColour=&H00101010,"
        "BorderStyle=1,Outline=3,Shadow=1,"
        "Alignment=2,MarginV=300'"
    )

    command = [
        "ffmpeg", "-y",
        "-f", "lavfi",
        "-i", "color=c=0x080f24:s=1080x1920:r=30",
        "-i", str(audio),
        "-vf", video_filter,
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

    print("Creating video with sentence captions...")
    subprocess.run(command, check=True)

    print("Video created:", output)


if __name__ == "__main__":
    create_video()
