import os
import sys
from dotenv import load_dotenv
from pathlib import Path
from typing import List

load_dotenv()

match: str = sys.argv[1]


directory: str = os.getenv("Directory")
if not directory:
    print("Error: 'Directory' not found in .env file.")
    sys.exit(1)

ignore = {".obsidian", "Images"}
target = Path(directory)

files: List[Path] = []


for file_path in target.rglob("*"):
    if not any(folder in file_path.parts for folder in ignore):
        if file_path.is_file():
            files.append(file_path)


for file_path in files:
    try:
        content = file_path.read_text(encoding="utf-8")
        
        if match in content:
            print(f"Match found in: {file_path}z")
            print()
            for line_num, line in enumerate(content.splitlines(), 1):
                    if match in line:
                        print(f"  Line {line_num}: {line.strip()}")
            print("-" * 30)
        
    except (UnicodeDecodeError, PermissionError) as e:
        print(f"Skipping {file_path.name}: {e}")




