from pathlib import Path
import sys

if __name__ == "__main__" :

    story_files = sorted(Path(".").glob("story*.txt"))

    if not story_files:
        print("ERROR: No story*.txt files found.")
        sys.exit(1)

    errors = []

    for path in story_files:
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{path}: file is not valid UTF-8")
            continue

        if not content.strip():
            errors.append(f"{path}: story is empty")

    if errors:
        print("Story validation failed:")
        for error in errors:
            print(f" - {error}")
        sys.exit(1)

    print(f"Validated {len(story_files)} story file(s).")
