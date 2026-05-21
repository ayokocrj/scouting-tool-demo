import sqlite3
import os

sql_dump_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\recovered_dump.sql"
new_db_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\new_database_v2.sqlite"

if os.path.exists(new_db_path):
    os.remove(new_db_path)

print("Reading recovered dump...")
with open(sql_dump_path, 'r', encoding='utf-8') as f:
    sql_text = f.read()

# State machine to split SQL statements correctly by non-quoted semicolons
def split_sql(sql_text):
    statements = []
    current_statement = []
    in_quote = False
    quote_char = None
    
    chars = list(sql_text)
    i = 0
    n = len(chars)
    while i < n:
        c = chars[i]
        current_statement.append(c)
        if c == "'" or c == '"':
            if not in_quote:
                in_quote = True
                quote_char = c
            elif quote_char == c:
                # Check for escaped quote in SQLite (e.g. '')
                if i + 1 < n and chars[i+1] == c:
                    current_statement.append(chars[i+1])
                    i += 1
                else:
                    in_quote = False
                    quote_char = None
        elif c == ';' and not in_quote:
            statements.append("".join(current_statement).strip())
            current_statement = []
        i += 1
    if current_statement:
        stmt = "".join(current_statement).strip()
        if stmt:
            statements.append(stmt)
    return statements

print("Parsing SQL statements...")
statements = split_sql(sql_text)
print(f"Parsed {len(statements)} statements.")

# Connect to new database
print(f"Creating new database at {new_db_path}...")
conn = sqlite3.connect(new_db_path)
cursor = conn.cursor()

# We will execute each statement, ignoring those that fail (e.g. truncated ones at the end)
print("Executing SQL statements...")
success_count = 0
error_count = 0

for i, stmt in enumerate(statements):
    stmt_clean = stmt.strip()
    if not stmt_clean:
        continue
    # If the statement is just transaction statements, let SQLite handle them or we can run them
    if stmt_clean.upper() in ["BEGIN TRANSACTION", "COMMIT"]:
        # Skip them since we will commit at the end, or we can execute them
        continue
    try:
        cursor.execute(stmt_clean)
        success_count += 1
    except Exception as e:
        error_count += 1
        if error_count <= 15:
            print(f"Error at statement {i+1}: {e}\nStatement starts with: {stmt_clean[:150]}...\n")

try:
    conn.commit()
except Exception as e:
    print(f"Final commit error: {e}")

print(f"\nRebuild process finished.")
print(f"Successful statements: {success_count}")
print(f"Failed/skipped statements: {error_count}")

# Verify integrity and tables
print("\nVerifying database...")
try:
    cursor.execute("PRAGMA integrity_check;")
    print(f"Integrity check: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Found {len(tables)} tables in new database:")
    for t in tables:
        try:
            cursor.execute(f"SELECT count(*) FROM [{t[0]}];")
            count = cursor.fetchone()[0]
            print(f" - {t[0]}: {count} rows")
        except Exception as e:
            print(f" - {t[0]}: error counting rows -> {e}")
except Exception as e:
    print(f"Verification failed: {e}")

conn.close()
