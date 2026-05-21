import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

file_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\endpoints_details.txt"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    for term in ["**`content` properties:**", "**`media` properties:**", "**`metrics` properties:**"]:
        pos = content.find(term)
        if pos != -1:
            print(f"\n=== {term} ===")
            print(content[pos:pos+1500])
        else:
            print(f"\n❌ Not found: {term}")
else:
    print(f"File not found: {file_path}")
