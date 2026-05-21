import subprocess
import time
import sys

def run_cmd(cmd, check=True):
    print(f"Executing: {cmd}")
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    if res.returncode != 0:
        print(f"Error executing command: {cmd}")
        print(f"Stdout: {res.stdout}")
        print(f"Stderr: {res.stderr}")
        if check:
            sys.exit(1)
    else:
        if res.stdout.strip():
            print(res.stdout.strip())
    return res

# 1. Stop n8n container
print("--- Stopping n8n container ---")
run_cmd('docker compose -f "c:\\Users\\caryl\\OneDrive\\Desktop\\Chasr prod\\infrastructure\\docker-compose.local.yml" down', check=False)

# 2. Clean up any existing temp_repair container
print("--- Cleaning up any existing temp_repair container ---")
run_cmd("docker rm -f temp_repair", check=False)

# 3. Start alpine container to mount the volume
print("--- Starting alpine temp_repair container ---")
run_cmd("docker run -d --name temp_repair -v infrastructure_n8n_local_data:/data alpine tail -f /dev/null")

# 4. Remove temporary sqlite journal files if present in the volume
print("--- Removing sqlite journal files from volume ---")
run_cmd("docker exec temp_repair rm -f /data/database.sqlite-wal /data/database.sqlite-shm", check=False)

# 5. Backup the old corrupted DB if it wasn't backed up, or overwrite
# Let's check if database.sqlite is in there and backup
print("--- Backing up old database inside volume ---")
run_cmd("docker exec temp_repair mv /data/database.sqlite /data/database.sqlite.corrupted_backup", check=False)

# 6. Copy the rebuilt DB into the volume
print("--- Copying new database to volume ---")
run_cmd('docker cp "c:\\Users\\caryl\\OneDrive\\Desktop\\Chasr prod\\scratch\\new_database_v3.sqlite" temp_repair:/data/database.sqlite')

# 7. Correct the file permissions to UID:GID 1000:1000
print("--- Adjusting permissions ---")
run_cmd("docker exec temp_repair chown 1000:1000 /data/database.sqlite")
run_cmd("docker exec temp_repair chmod 600 /data/database.sqlite")

# 8. Verify the file list in the volume
print("--- Verifying files in volume ---")
run_cmd("docker exec temp_repair ls -la /data")

# 9. Stop and remove the temp container
print("--- Removing temp_repair container ---")
run_cmd("docker rm -f temp_repair")

# 10. Start n8n container
print("--- Starting n8n container ---")
run_cmd('docker compose -f "c:\\Users\\caryl\\OneDrive\\Desktop\\Chasr prod\\infrastructure\\docker-compose.local.yml" up -d')

# 11. Wait for n8n to start and print logs
print("--- Waiting for n8n to initialize ---")
for i in range(5):
    time.sleep(3)
    print(f"Checking logs (attempt {i+1}/5)...")
    res = run_cmd("docker logs n8n_chasr_local", check=False)
    if "Editor is now accessible via" in res.stdout or "Editor is now accessible via" in res.stderr:
        print("n8n is UP and editor is accessible!")
        break
    if "SQLITE_ERROR" in res.stdout or "SQLITE_ERROR" in res.stderr:
        print("WARNING: SQLITE_ERROR found in logs!")
        break

print("Deploy process finished!")
