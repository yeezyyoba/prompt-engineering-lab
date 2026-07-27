"""
generate_outputs.py (Google Gemini version)

Reads each prompt file in prompts/, extracts just the actual prompt text
(the part inside the ``` code fence), sends it to the free Gemini API,
and writes the live response into outputs/, overwriting the hand-written
versions from Lesson 1.

Usage:
    export GOOGLE_API_KEY="your-key-here"
    python generate_outputs.py

Get a free key at: https://aistudio.google.com
"""

import os
import re
from google import genai

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

# (prompt file, output file)
JOBS = [
    ("prompts/01_plain.md", "outputs/01_plain_output.md"),
    ("prompts/02_few_shot.md", "outputs/02_few_shot_output.md"),
    ("prompts/03_chain_of_thought.md", "outputs/03_chain_of_thought_output.md"),
]


def extract_prompt(md_path: str) -> str:
    """Pull just the text inside the ``` code fence out of a prompt .md file."""
    with open(md_path) as f:
        content = f.read()

    match = re.search(r"```(?:\w*)\n(.*?)```", content, re.DOTALL)
    if not match:
        raise ValueError(f"No code fence found in {md_path} — check formatting")
    return match.group(1).strip()


def main():
    for prompt_path, output_path in JOBS:
        prompt_text = extract_prompt(prompt_path)
        print(f"→ Sending {prompt_path} to Gemini API...")

        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt_text,
        )

        output_text = response.text

        with open(output_path, "w") as f:
            f.write(f"# Live output from Gemini API\n\n{output_text}\n")

        print(f"✓ Saved real response to {output_path}\n")


if __name__ == "__main__":
    main()
