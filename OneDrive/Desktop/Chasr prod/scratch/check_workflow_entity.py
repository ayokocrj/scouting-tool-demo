with open(r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\scratch\recovered_dump.sql", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if 'INSERT INTO "workflow_entity"' in line:
            print(f"{i+1}: {line[:100]}")
