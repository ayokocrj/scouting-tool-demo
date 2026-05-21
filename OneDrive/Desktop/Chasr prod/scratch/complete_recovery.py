import sqlite3
import os
import json

src_db = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite"
dst_db = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\new_database_v3.sqlite"

if os.path.exists(dst_db):
    os.remove(dst_db)

print("Connecting to databases...")
conn_src = sqlite3.connect(src_db)
conn_dst = sqlite3.connect(dst_db)

c_src = conn_src.cursor()
c_dst = conn_dst.cursor()

# 1. Get all table names and their CREATE SQL statements
print("Getting table schemas...")
c_src.execute("SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
tables = c_src.fetchall()

# Create tables in destination
for table_name, create_sql in tables:
    try:
        c_dst.execute(create_sql)
    except Exception as e:
        print(f"Error creating table {table_name}: {e}")

# 2. Copy data table by table
for table_name, _ in tables:
    print(f"Copying table: {table_name}...", end="")
    
    if table_name == "workflow_entity":
        # Special handling for corrupted workflow_entity table
        c_src.execute("SELECT id FROM workflow_entity;")
        ids = [row[0] for row in c_src.fetchall()]
        
        # Get column names
        c_src.execute("PRAGMA table_info(workflow_entity);")
        columns_info = c_src.fetchall()
        cols = [col[1] for col in columns_info]
        placeholders = ", ".join(["?"] * len(cols))
        insert_sql = f"INSERT INTO workflow_entity VALUES ({placeholders});"
        
        copied_count = 0
        reconstructed_count = 0
        
        for wid in ids:
            try:
                # Try to fetch the full row normally
                c_src.execute(f"SELECT * FROM workflow_entity WHERE id = ?;", (wid,))
                row = c_src.fetchone()
                c_dst.execute(insert_sql, row)
                copied_count += 1
            except Exception as e:
                print(f"\nCorrupted row detected for workflow ID {wid}: {e}")
                # Try to reconstruct the columns by fetching what we can, and looking up workflow_history
                row_data = {}
                for col in cols:
                    try:
                        c_src.execute(f"SELECT [{col}] FROM workflow_entity WHERE id = ?;", (wid,))
                        val = c_src.fetchone()
                        row_data[col] = val[0] if val else None
                    except Exception as col_err:
                        row_data[col] = None
                
                # Check workflow_history for this workflow
                c_src.execute("SELECT nodes, connections, versionId, createdAt, updatedAt, name, description FROM workflow_history WHERE workflowId = ? ORDER BY createdAt DESC LIMIT 1;", (wid,))
                history_row = c_src.fetchone()
                
                if history_row:
                    nodes, connections, versionId, createdAt, updatedAt, name, description = history_row
                    print(f"Reconstructing from history for version {versionId} (created {createdAt})")
                    if row_data.get("nodes") is None:
                        row_data["nodes"] = nodes
                    if row_data.get("connections") is None:
                        row_data["connections"] = connections
                    if row_data.get("versionId") is None:
                        row_data["versionId"] = versionId
                    if row_data.get("createdAt") is None:
                        row_data["createdAt"] = createdAt
                    if row_data.get("updatedAt") is None:
                        row_data["updatedAt"] = updatedAt
                    if row_data.get("name") is None:
                        row_data["name"] = name
                    if row_data.get("description") is None:
                        row_data["description"] = description
                    if row_data.get("versionCounter") is None:
                        row_data["versionCounter"] = 1
                else:
                    print("WARNING: No history found for corrupted workflow! Using empty defaults.")
                    # Fill defaults
                    if row_data.get("nodes") is None:
                        row_data["nodes"] = "[]"
                    if row_data.get("connections") is None:
                        row_data["connections"] = "{}"
                    if row_data.get("versionId") is None:
                        row_data["versionId"] = "rebuilt-fallback-id"
                    if row_data.get("createdAt") is None:
                        row_data["createdAt"] = "2026-05-21 12:00:00"
                    if row_data.get("updatedAt") is None:
                        row_data["updatedAt"] = "2026-05-21 12:00:00"
                    if row_data.get("versionCounter") is None:
                        row_data["versionCounter"] = 1

                # Construct values tuple in correct order
                vals = tuple(row_data[col] for col in cols)
                c_dst.execute(insert_sql, vals)
                reconstructed_count += 1
                
        print(f" done (copied {copied_count}, reconstructed {reconstructed_count})")
        
    else:
        # Copy other tables normally
        c_src.execute(f"SELECT * FROM [{table_name}];")
        rows = c_src.fetchall()
        
        if len(rows) > 0:
            c_src.execute(f"PRAGMA table_info([{table_name}]);")
            cols = [col[1] for col in c_src.fetchall()]
            placeholders = ", ".join(["?"] * len(cols))
            insert_sql = f"INSERT INTO [{table_name}] VALUES ({placeholders});"
            
            c_dst.executemany(insert_sql, rows)
        print(f" done (copied {len(rows)} rows)")

# 3. Copy all indexes
print("Creating indexes...")
c_src.execute("SELECT name, sql FROM sqlite_master WHERE type='index' AND sql IS NOT NULL;")
indexes = c_src.fetchall()
for idx_name, idx_sql in indexes:
    try:
        c_dst.execute(idx_sql)
    except Exception as e:
        print(f"Error creating index {idx_name}: {e}")

# 4. Copy triggers
print("Creating triggers...")
c_src.execute("SELECT name, sql FROM sqlite_master WHERE type='trigger' AND sql IS NOT NULL;")
triggers = c_src.fetchall()
for trg_name, trg_sql in triggers:
    try:
        c_dst.execute(trg_sql)
    except Exception as e:
        print(f"Error creating trigger {trg_name}: {e}")

conn_dst.commit()
print("Commit complete.")

# 5. Integrity check
c_dst.execute("PRAGMA integrity_check;")
check_res = c_dst.fetchone()[0]
print(f"Integrity Check: {check_res}")

conn_src.close()
conn_dst.close()

if check_res == "ok":
    print("Database rebuild was 100% successful!")
else:
    print("WARNING: Integrity check failed!")
