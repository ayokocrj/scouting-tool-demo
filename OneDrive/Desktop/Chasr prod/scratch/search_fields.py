import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\endpoints_details.txt"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Search for all matches of properties tables or descriptions for "media" or "content"
    # inside workspace top-ads response schema
    lines = content.splitlines()
    found = 0
    for idx, line in enumerate(lines):
        if "mediaUrl" in line or "videoUrl" in line or "body" in line or "transcript" in line:
            print(f"L{idx+1}: {line}")
            found += 1
            if found > 40:
                print("... truncated list ...")
                break
else:
    print("file not found")
