import os

file_path = r"C:\Users\caryl\.gemini\antigravity\brain\f4975f7d-35d3-4d51-b0a3-33243b55f96c\.system_generated\steps\1194\content.md"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    
    lines = content.splitlines()
    for idx, line in enumerate(lines):
        if "workspace/scaling-ads" in line or "workspace/top-ads" in line:
            print(f"--- Line {idx+1} ---")
            start = max(0, idx - 5)
            end = min(len(lines), idx + 25)
            for i in range(start, end):
                print(f"{i+1}: {lines[i]}")
            print("-" * 50)
else:
    print(f"File not found: {file_path}")
