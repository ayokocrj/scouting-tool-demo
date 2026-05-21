import sqlite3
import os

db_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite"
wal_path = db_path + "-wal"
shm_path = db_path + "-shm"

print(f"Checking database files at {db_path}...")
print(f"database.sqlite exists: {os.path.exists(db_path)}, size: {os.path.getsize(db_path) if os.path.exists(db_path) else 'N/A'}")
print(f"database.sqlite-wal exists: {os.path.exists(wal_path)}, size: {os.path.getsize(wal_path) if os.path.exists(wal_path) else 'N/A'}")
print(f"database.sqlite-shm exists: {os.path.exists(shm_path)}, size: {os.path.getsize(shm_path) if os.path.exists(shm_path) else 'N/A'}")

try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # Check integrity
    print("\nRunning PRAGMA integrity_check...")
    cursor.execute("PRAGMA integrity_check;")
    result = cursor.fetchall()
    print("Integrity check result:")
    for row in result:
        print(row)
        
    # List tables
    print("\nListing tables:")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Found {len(tables)} tables:")
    for t in tables:
        print(f" - {t[0]}")
        
    # Count workflows
    if ('workflow_entity',) in tables:
        cursor.execute("SELECT count(*) FROM workflow_entity;")
        print(f"\nWorkflows count: {cursor.fetchone()[0]}")
    else:
        print("\nworkflow_entity table not found!")

    # Count credentials
    if ('credentials_entity',) in tables:
        cursor.execute("SELECT count(*) FROM credentials_entity;")
        print(f"Credentials count: {cursor.fetchone()[0]}")
    else:
        print("credentials_entity table not found!")
        
    conn.close()
except Exception as e:
    print(f"\nError during check: {e}")
