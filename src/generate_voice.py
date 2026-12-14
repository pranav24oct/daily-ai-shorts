

import asyncio
from pathlib import Path
import edge_tts

# Voice: Indian English female voice
VOICE = "en-IN-NeerjaNeural"

async def generate_voice():
    script_file = Path("output/script.txt")
    audio_file = Path("output/voice.mp3")

    if not script_file.exists():
        raise FileNotFoundError("Script file not found!")

    script = script_file.read_text(encoding="utf-8").strip()

    if not script:
        raise ValueError("Script is empty!")

    print("Generating AI voice...")

    communicate = edge_tts.Communicate(
        text=script,
        voice=VOICE,
        rate="+5%"
    )

    await communicate.save(str(audio_file))

    print(f"Voice generated successfully: {audio_file}")

if __name__ == "__main__":
    asyncio.run(generate_voice())
