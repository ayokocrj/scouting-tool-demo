import os

file_path = r"C:\Users\caryl\.gemini\antigravity\brain\f4975f7d-35d3-4d51-b0a3-33243b55f96c\.system_generated\steps\1194\content.md"

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    
    # search for "**`content` properties:**"
    pos = content.find("**`content` properties:**")
    if pos != -1:
        print("Found content properties:")
        print(content[pos:pos+2000])
    else:
        print("content properties not found")
        
    pos_media = content.find("**`media` properties:**")
    if pos_media != -1:
        print("\nFound media properties:")
        print(content[pos_media:pos_media+2000])
        
    pos_metrics = content.find("**`metrics` properties:**")
    if pos_metrics != -1:
        print("\nFound metrics properties:")
        print(content[pos_metrics:pos_metrics+2000])
else:
    print("Docs file not found")
