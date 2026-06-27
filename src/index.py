import json
import os
import sys
from dotenv import load_dotenv
from pathlib import Path
from typing import List

load_dotenv()

def build_index():
    dir_setting = os.getenv("Directory")
    index_setting = os.getenv("IndexFile")
    
    if not dir_setting or not index_setting:
        print("Error: 'Directory' or 'IndexFile' missing from .env configuration.")
        sys.exit(1)
        
    target_dir = Path(dir_setting)
    index_file_path = target_dir / index_setting
    
    ignore = {".obsidian", "Images"}

    if index_file_path.is_file():
        return 1
        
    try:
        with open(index_file_path, "x", encoding="utf-8") as f:
            
            json.dump({}, f)
            return 2
            
    except FileExistsError:
        print("Error: That file already exists! Aborting to protect data.")
        return 1
