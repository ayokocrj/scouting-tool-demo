import sqlite3
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

db_path = r"scratch/database.sqlite"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

def unpack_flatted(flatted_list):
    cache = {}
    def parse_value(val):
        if isinstance(val, str) and val.isdigit():
            idx = int(val)
            if idx < len(flatted_list):
                if idx in cache:
                    return cache[idx]
                
                raw_item = flatted_list[idx]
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
    return parse_value("0")

# Query all execution data
cursor.execute("SELECT executionId, data FROM execution_data;")
rows = cursor.fetchall()

total_input_tokens = 0
total_output_tokens = 0
total_calls = 0

print("Scanning execution metadata...")

# We will recursively search the dict/list for token counts
def search_tokens(obj):
    global total_input_tokens, total_output_tokens, total_calls
    if isinstance(obj, dict):
        # Look for usageMetadata
        # format 1: usageMetadata: { promptTokens: X, candidatesTokens: Y, totalTokens: Z }
        # format 2: usage_metadata: { prompt_token_count: X, candidates_token_count: Y }
        # format 3: metadata: { usage: ... }
        # Let's inspect keys
        has_usage = False
        for k, v in obj.items():
            if k.lower() in ("usagemetadata", "usage_metadata"):
                # found usage metadata!
                if isinstance(v, dict):
                    prompt = v.get("promptTokens") or v.get("promptTokenCount") or v.get("prompt_token_count") or v.get("inputTokens")
                    candidates = v.get("candidatesTokens") or v.get("candidatesTokenCount") or v.get("candidates_token_count") or v.get("outputTokens")
                    if prompt is not None:
                        total_input_tokens += int(prompt)
                        has_usage = True
                    if candidates is not None:
                        total_output_tokens += int(candidates)
                        has_usage = True
            elif k.lower() == "usage" and isinstance(v, dict):
                prompt = v.get("prompt_tokens") or v.get("input_tokens")
                completion = v.get("completion_tokens") or v.get("output_tokens")
                if prompt is not None:
                    total_input_tokens += int(prompt)
                    has_usage = True
                if completion is not None:
                    total_output_tokens += int(completion)
                    has_usage = True
            else:
                search_tokens(v)
        if has_usage:
            total_calls += 1
    elif isinstance(obj, list):
        for el in obj:
            search_tokens(el)

for row in rows:
    exec_id = row[0]
    try:
        flatted = json.loads(row[1])
        unpacked = unpack_flatted(flatted)
        search_tokens(unpacked)
    except Exception as e:
        print(f"Error parsing exec {exec_id}: {e}")

print("\n--- Token Usage in n8n ---")
print(f"Total model completions analyzed: {total_calls}")
print(f"Total Input Tokens: {total_input_tokens}")
print(f"Total Output Tokens: {total_output_tokens}")

# Gemini 2.5 Flash prices:
# Input: $0.075 / million tokens ($0.000000075 per token)
# Output: $0.30 / million tokens ($0.0000003 per token)
input_cost = (total_input_tokens / 1_000_000) * 0.075
output_cost = (total_output_tokens / 1_000_000) * 0.30
total_cost = input_cost + output_cost

print(f"\n--- Cost Calculation (Gemini 2.5 Flash) ---")
print(f"Input Cost: ${input_cost:.6f}")
print(f"Output Cost: ${output_cost:.6f}")
print(f"Total Cost: ${total_cost:.6f}")

conn.close()
