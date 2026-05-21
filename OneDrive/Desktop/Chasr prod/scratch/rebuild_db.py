import sqlite3
import os

sql_dump_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\recovered_dump.sql"
new_db_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\new_database.sqlite"

if os.path.exists(new_db_path):
    os.remove(new_db_path)

print("Reading recovered dump...")
with open(sql_dump_path, 'r', encoding='utf-8') as f:
    sql_lines = f.readlines()

# Clean up or check if we need to add COMMIT
if sql_lines and not sql_lines[-1].strip().upper() == "COMMIT;":
    print("Appending COMMIT; to dump lines...")
    sql_lines.append("\nCOMMIT;\n")

# Connect to new database
print(f"Creating new database at {new_db_path}...")
conn = sqlite3.connect(new_db_path)
cursor = conn.cursor()

# We will execute line by line to handle errors gracefully
print("Executing SQL statements...")
success_count = 0
error_count = 0

# Join multi-line SQL statements or execute them line by line
# Since iterdump outputs one complete statement per line (usually),
# let's try executing line by line.
for i, line in enumerate(sql_lines):
    stmt = line.strip()
    if not stmt:
        continue
    try:
        cursor.execute(stmt)
        success_count += 1
    except Exception as e:
        # If transaction commit fails, print it
        if "COMMIT" in stmt.upper():
            print(f"Commit error at line {i+1}: {e}")
        error_count += 1
        # Print a few errors to see what fails
        if error_count <= 10:
            print(f"Error at line {i+1} executing: {stmt[:100]}... -> {e}")

try:
    conn.commit()
except Exception as e:
    print(f"Final commit error: {e}")

print(f"\nRebuild process finished.")
print(f"Successful statements: {success_count}")
print(f"Failed statements: {error_count}")

# Verify database integrity and structure
print("\nVerifying new database...")
try:
    cursor.execute("PRAGMA integrity_check;")
    print(f"Integrity check: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Found {len(tables)} tables in new database:")
    for t in tables:
        # Get count
        try:
            cursor.execute(f"SELECT count(*) FROM {t[0]};")
            count = cursor.fetchone()[0]
            print(f" - {t[0]}: {count} rows")
        except Exception as e:
            print(f" - {t[0]}: error counting rows -> {e}")
except Exception as e:
    print(f"Verification failed: {e}")

conn.close()
