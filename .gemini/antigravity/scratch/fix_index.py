import os

path = r"c:\Users\caryl\.gemini\antigravity\scratch\index.html"
print(f"Reading {path}")

with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")

# Indices to keep: 0-942 (Line 1-943) and 1136-end (Line 1137-end)
# Lines to delete: 944-1136 (Indices 943-1135)

new_lines = lines[:943] + lines[1136:]

print(f"New total lines: {len(new_lines)}")

with open(path, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("File updated successfully.")
