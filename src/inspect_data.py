import json

with open("/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl", "r") as f:
    first = json.loads(next(f))

print("=== KEYS ===")
for key in first.keys():
    print(key)

print("\n=== SAMPLE ===")
for k, v in first.items():
    print(f"\n{k}:")
    print(v)