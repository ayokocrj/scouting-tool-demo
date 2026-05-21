import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\endpoints_details.txt"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    pos = content.find("brandtracker, ad, metrics")
    if pos != -1:
        print("Found brandtracker, ad, metrics block:")
        # Print 50 lines after it to see where media, content etc are defined
        lines = content[pos:pos+5000].splitlines()
        for idx, line in enumerate(lines[:100]):
            print(f"{idx+1}: {line}")
    else:
        print("Not found brandtracker, ad, metrics")
else:
    print("file not found")
