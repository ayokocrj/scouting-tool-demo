import os

file_path = r"C:\Users\caryl\.gemini\antigravity\brain\f4975f7d-35d3-4d51-b0a3-33243b55f96c\.system_generated\steps\1122\content.md"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    
    term = "winning"
    idx = 0
    while True:
        pos = content.lower().find(term, idx)
        if pos == -1:
            break
        print(f"Found '{term}' at position {pos}")
        print("Context:")
        print(content[max(0, pos-100):min(len(content), pos+200)])
        print("-" * 50)
        idx = pos + len(term)
else:
    print("File not found")
