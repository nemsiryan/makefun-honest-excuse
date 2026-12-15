"""Write and print the honest excuse entry."""

from pathlib import Path

text = "Sorry, I estimated two hours, spent six polishing the filename, then realized the actual task was still untouched underneath it."

output_path = Path("/output/entry.txt")
try:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
except OSError:
    output_path = Path("entry.txt")
    output_path.write_text(text, encoding="utf-8")

print(text)
