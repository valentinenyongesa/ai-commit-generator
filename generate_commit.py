import subprocess
import requests

# Get staged git changes
try:
    diff = subprocess.check_output(
        ["git", "diff", "--cached"],
        text=True
    )
except subprocess.CalledProcessError:
    print("Error reading Git diff.")
    exit()

if not diff.strip():
    print("No staged changes found.")
    exit()

prompt = f"""
Generate ONE concise and professional Git commit message for these code changes.

Rules:
- Output ONLY the commit message.
- Keep it under 60 characters if possible.
- Use conventional commit style.

Code changes:

{diff}
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }
)

if response.status_code == 200:
    print("\nSuggested Commit Message:\n")
    print(response.json()["response"].strip())
else:
    print("Error:", response.text)