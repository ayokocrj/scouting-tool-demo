import sqlite3
import os

db_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite"
dump_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\recovered_dump.sql"

print("Attempting to dump database using iterdump()...")
try:
    con = sqlite3.connect(db_path)
    with open(dump_path, 'w', encoding='utf-8') as f:
        for line in con.iterdump():
            f.write('%s\n' % line)
    print(f"Dump complete! Saved to {dump_path}")
    con.close()
except Exception as e:
    print(f"Failed to dump database: {e}")
    if os.path.exists(dump_path):
        print(f"Dump file size: {os.path.getsize(dump_path)} bytes")
