import sqlite3
import os

src_db = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite"
dst_db = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\new_database_v2.sqlite"

print(f"Connecting to databases...")
conn_src = sqlite3.connect(src_db)
conn_dst = sqlite3.connect(dst_db)

c_src = conn_src.cursor()
c_dst = conn_dst.cursor()

missing_tables = ['workflow_history', 'workflow_publish_history', 'workflow_published_version', 'workflow_statistics', 'workflows_tags']

for table in missing_tables:
    print(f"\nProcessing table: {table}")
    
    # 1. Get CREATE TABLE statement
    c_src.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?;", (table,))
    create_sql = c_src.fetchone()[0]
    print(f"Schema: {create_sql}")
    
    # Create table in destination
    try:
        c_dst.execute(create_sql)
        print("Table created in destination.")
    except Exception as e:
        print(f"Failed to create table: {e}")
        
    # 2. Get data
    c_src.execute(f"SELECT * FROM [{table}];")
    rows = c_src.fetchall()
    print(f"Found {len(rows)} rows to copy.")
    
    if len(rows) > 0:
        # Get column names
        c_src.execute(f"PRAGMA table_info([{table}]);")
        cols = [col[1] for col in c_src.fetchall()]
        placeholders = ", ".join(["?"] * len(cols))
        insert_sql = f"INSERT INTO [{table}] VALUES ({placeholders});"
        
        c_dst.executemany(insert_sql, rows)
        print(f"Inserted {len(rows)} rows into destination.")

    # 3. Get associated indexes
    c_src.execute("SELECT sql FROM sqlite_master WHERE type='index' AND tbl_name=?;", (table,))
    indexes = c_src.fetchall()
    for idx in indexes:
        if idx[0]:  # Make sure sql is not null (auto-generated index from primary keys are null)
            print(f"Creating index: {idx[0]}")
            try:
                c_dst.execute(idx[0])
            except Exception as e:
                print(f"Failed to create index: {e}")

# Commit changes
conn_dst.commit()
print("\nAll missing tables processed successfully!")

# Double check that we have them in the destination db now
c_dst.execute("SELECT name FROM sqlite_master WHERE type='table';")
dst_tables = [t[0] for t in c_dst.fetchall()]
print(f"\nTables in rebuilt DB now ({len(dst_tables)} tables):")
print(dst_tables)

conn_src.close()
conn_dst.close()
