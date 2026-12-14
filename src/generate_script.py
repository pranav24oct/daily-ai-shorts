
import random
from pathlib import Path

SCRIPTS = [
    {
        "topic": "AI Productivity",
        "script": """
Kya aap jaante ho AI aapka daily kaam easy bana sakta hai?
AI productivity tools ki help se aap notes summarize,
ideas organize aur repetitive tasks automate kar sakte ho.
For example, students apne long notes ko short summaries
mein convert kar sakte hain.
Technology ko smartly use karo!
Follow for more AI updates.
"""
    },
    {
        "topic": "AI Image Generation",
        "script": """
Imagine karo, aap sirf text likho aur AI image create kar de!
AI image generators text prompts ko visuals mein convert
kar sakte hain.
For example, aap ek futuristic city describe karo
aur tool uska visual bana sakta hai.
Creative ideas ko explore karo!
Follow for more technology updates.
"""
    },
    {
        "topic": "AI Study Tools",
        "script": """
Students ke liye AI ek useful learning assistant ban sakta hai!
AI tools difficult topics ko simple language mein explain,
practice questions create aur notes organize karne mein
help kar sakte hain.
Lekin answers ko verify karna bhi zaroori hai.
Learn smarter, not blindly!
Follow for more AI tips.
"""
    },
    {
        "topic": "AI Coding",
        "script": """
Coding seekh rahe ho? AI tools aapke coding journey mein
help kar sakte hain!
Ye code explain kar sakte hain, errors samajhne mein
help kar sakte hain aur examples suggest kar sakte hain.
But remember, code ko khud test karna zaroori hai.
Follow for more tech updates!
"""
    },
    {
        "topic": "AI Translation",
        "script": """
Language barrier ab learning ke raste mein rukawat nahi!
AI translation tools different languages ke text ko
translate karne mein help karte hain.
Lekin technical aur complex sentences ko manually
check karna important hai.
Explore technology with curiosity!
Follow for more AI facts.
"""
    }
]

def generate_script():
    selected = random.choice(SCRIPTS)

    output_folder = Path("output")
    output_folder.mkdir(parents=True, exist_ok=True)

    script_file = output_folder / "script.txt"
    script_file.write_text(
        selected["script"].strip(),
        encoding="utf-8"
    )

    print("Script prepared successfully!")
    print("Topic:", selected["topic"])
    print("\n", selected["script"])

if __name__ == "__main__":
    generate_script()
