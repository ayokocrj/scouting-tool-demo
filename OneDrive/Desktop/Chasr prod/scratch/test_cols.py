import sqlite3
conn = sqlite3.connect(r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\database.sqlite")
c = conn.cursor()
columns = ['id', 'name', 'active', 'nodes', 'connections', 'settings', 'staticData', 'pinData', 'versionId', 'triggerCount', 'meta', 'parentFolderId', 'createdAt', 'updatedAt', 'isArchived', 'versionCounter', 'description', 'activeVersionId']
for col in columns:
    try:
        c.execute(f'SELECT "{col}" FROM workflow_entity WHERE id = "t72SglhW5qLXwtVX";')
        c.fetchone()
        print(f'{col}: SUCCESS')
    except Exception as e:
        print(f'{col}: FAILED -> {e}')
conn.close()
