import json
import os
import sys





def build_index(target_dir, index_file_path, ignore):
    if index_file_path.is_file():
        return 1
        
    try:
        with open(index_file_path, "x", encoding="utf-8") as f:
            
            json.dump({}, f)
            return 2
            
    except FileExistsError:
        print("Error: That file already exists! Aborting to protect data.")
        return 1
    
def createDictionary():
    pass
