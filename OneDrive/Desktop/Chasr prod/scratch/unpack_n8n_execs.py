import sqlite3
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

db_path = r"scratch/database.sqlite"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

def unpack_flatted(flatted_list):
    # n8n's flatted representation represents pointers as indices (strings of integers)
    # Let's write a parser that resolves all pointers recursively.
    cache = {}
    
    def parse_value(val):
        if isinstance(val, str) and val.isdigit():
            idx = int(val)
            if idx < len(flatted_list):
                if idx in cache:
                    return cache[idx]
                
                raw_item = flatted_list[idx]
                # To prevent infinite recursion in circular structures:
                if isinstance(raw_item, dict):
                    res = {}
                    cache[idx] = res
                    for k, v in raw_item.items():
                        res[k] = parse_value(v)
                    return res
                elif isinstance(raw_item, list):
                    res = []
                    cache[idx] = res
                    for x in raw_item:
                        res.append(parse_value(x))
                    return res
                else:
                    cache[idx] = raw_item
                    return raw_item
        return val

    # Start at index 0 which is the root
    return parse_value("0")

cursor.execute("SELECT id, finished, mode, status, workflowId, startedAt, stoppedAt FROM execution_entity ORDER BY id DESC;")
executions = {row[0]: {"finished": row[1], "mode": row[2], "status": row[3], "workflowId": row[4], "startedAt": row[5], "stoppedAt": row[6]} for row in cursor.fetchall()}

cursor.execute("SELECT executionId, data FROM execution_data ORDER BY executionId DESC;")
rows = cursor.fetchall()

total_runs_summary = []

for row in rows:
    exec_id = row[0]
    exec_info = executions.get(exec_id, {})
    
    try:
        flatted_data = json.loads(row[1])
        unpacked = unpack_flatted(flatted_data)
        
        # Now unpacked is the fully resolved dict!
        run_data = unpacked.get("resultData", {}).get("runData", {})
        
        gemini_runs = {}
        for node_name, runs in run_data.items():
            # Check if this node is a Gemini node or Model node
            is_gemini = "gemini" in node_name.lower() or "chat model" in node_name.lower()
            if is_gemini and isinstance(runs, list):
                # Count successful vs failed runs
                successes = 0
                failures = 0
                for run in runs:
                    # check if run failed
                    # in n8n execution data, a node run can contain executionTime, startTime, etc.
                    # and an 'error' object or field if it failed.
                    # Let's inspect the keys of run
                    # A run is usually a list of tasks or execution objects
                    # Let's check:
                    if isinstance(run, list):
                        for subrun in run:
                            if isinstance(subrun, dict) and "error" in subrun:
                                failures += 1
                            else:
                                successes += 1
                    elif isinstance(run, dict):
                        if "error" in run or "error" in run.get("data", {}):
                            failures += 1
                        else:
                            successes += 1
                    else:
                        successes += 1
                        
                gemini_runs[node_name] = {"success": successes, "fail": failures}
                
        if gemini_runs:
            total_runs_summary.append({
                "exec_id": exec_id,
                "workflow_id": exec_info.get("workflowId"),
                "status": exec_info.get("status"),
                "started_at": exec_info.get("startedAt"),
                "runs": gemini_runs
            })
            
    except Exception as e:
        print(f"Error resolving execution {exec_id}: {e}")

print("\n--- Summary of Gemini Executions in n8n ---")
grand_total_success = 0
grand_total_fail = 0

for item in sorted(total_runs_summary, key=lambda x: x["exec_id"]):
    print(f"\nExecution #{item['exec_id']} (Workflow: {item['workflow_id']}, Status: {item['status']}, Date: {item['started_at']})")
    for node_name, counts in item["runs"].items():
        print(f" - {node_name}: Successes: {counts['success']}, Failures: {counts['fail']}")
        grand_total_success += counts['success']
        grand_total_fail += counts['fail']

print("\n=============================================")
print(f"Grand Total Success Node Runs: {grand_total_success}")
print(f"Grand Total Failed Node Runs: {grand_total_fail}")
print(f"Grand Total Gemini Node Executions: {grand_total_success + grand_total_fail}")
print("=============================================")

conn.close()
