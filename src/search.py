from index import build_index
from dotenv import load_dotenv
from pathlib import Path
import os, sys

load_dotenv()

dir_setting = os.getenv("Directory")
index_setting = os.getenv("IndexFile")

if not dir_setting or not index_setting:
    print("Error: 'Directory' or 'IndexFile' missing from .env configuration.")
    sys.exit(1)
    
target_dir = Path(dir_setting)
index_file_path = target_dir / index_setting
ignore = {".obsidian", "Images"}

status = build_index(target_dir, index_file_path, ignore)

if status == 1:
    print("Exists")
else:
    print("Created")