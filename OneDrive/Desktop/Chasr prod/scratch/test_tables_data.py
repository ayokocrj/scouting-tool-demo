import sqlite3
conn = sqlite3.connect(r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite")
c = conn.cursor()
tables = ['workflow_history', 'workflow_publish_history', 'workflow_published_version', 'workflow_statistics', 'workflows_tags']
for t in tables:
    try:
        c.execute(f'SELECT * FROM [{t}];')
        rows = c.fetchall()
        print(f'{t}: successfully read {len(rows)} rows.')
    except Exception as e:
        print(f'{t}: FAILED -> {e}')
conn.close()
