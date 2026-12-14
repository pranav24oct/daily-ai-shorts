
import os
from pathlib import Path
from google import genai

# Check whether the Gemini API key is available
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Add it to GitHub Secrets.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Instructions for generating the YouTube Short
prompt = """
You are a professional YouTube Shorts scriptwriter.

Create one original YouTube Shorts script about an interesting
AI tool, technology update, or useful technology concept.

Requirements:
- Language: Natural Hindi mixed with English (Hinglish).
- Duration: Approximately 35–45 seconds.
- Start with an attention-grabbing hook.
- Explain the topic in simple language.
- Include one practical example or use case.
- End with a short call to action.
- Make the information accurate. Do not invent facts.
- Avoid unnecessary introductions.
- Return only the spoken script.
- Do not include headings, timestamps, or camera directions.
"""

# Generate the script
print("Generating your YouTube Shorts script...")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

script = response.text

if not script:
    raise ValueError("Gemini returned an empty script.")

# Save the script
output_folder = Path("output")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "script.txt"
output_file.write_text(script.strip(), encoding="utf-8")

print("Script generated successfully!")
print(f"Saved to: {output_file}")
print("\nGenerated script:\n")
print(script)
