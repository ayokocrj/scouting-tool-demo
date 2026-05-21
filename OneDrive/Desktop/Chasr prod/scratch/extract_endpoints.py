import os

file_path = r"C:\Users\caryl\.gemini\antigravity\brain\f4975f7d-35d3-4d51-b0a3-33243b55f96c\.system_generated\steps\1194\content.md"
out_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\endpoints_details.txt"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    
    lines = content.splitlines()
    with open(out_path, "w", encoding="utf-8") as out:
        for idx, line in enumerate(lines):
            if "GET /v1/workspace/top-ads" in line or "GET /v1/workspace/scaling-ads" in line:
                out.write(f"=== Found at line {idx+1} ===\n")
                start = max(0, idx - 5)
                end = min(len(lines), idx + 80)
                for i in range(start, end):
                    out.write(f"{i+1}: {lines[i]}\n")
                out.write("\n" + "="*50 + "\n\n")
    print(f"Done! Written to {out_path}")
else:
    print("Docs file not found")
