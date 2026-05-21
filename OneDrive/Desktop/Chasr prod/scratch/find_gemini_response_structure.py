import sqlite3
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

db_path = r"scratch/database.sqlite"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get execution ID 18
cursor.execute("SELECT data FROM execution_data WHERE executionId = 18;")
row = cursor.fetchone()

if row:
    raw_data = row[0]
    # Let's search for "tokens" or "usage" in the raw string (case insensitive)
    # We will find the surrounding characters
    raw_lower = raw_data.lower()
    
    # Find positions of "token"
    start_pos = 0
    while True:
        pos = raw_lower.find("token", start_pos)
        if pos == -1:
            break
        # Print a snippet of 200 characters around the position
        start = max(0, pos - 100)
        end = min(len(raw_data), pos + 100)
        print(f"--- Found 'token' at position {pos} ---")
        print(raw_data[start:end])
        start_pos = pos + 1
        if start_pos >= len(raw_data):
            break

conn.close()
