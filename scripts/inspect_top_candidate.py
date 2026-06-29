from src.load_data import load_candidates

PATH = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"
TARGET_ID = "CAND_0000422"

candidates = load_candidates(PATH)

for c in candidates:
    if c["candidate_id"] == TARGET_ID:
        print(c["profile"])
        print("\nCAREER:")
        for job in c["career_history"]:
            print(job["title"], "-", job["company"])
            print(job["description"])
            print()
        print("\nSKILLS:")
        print([s["name"] for s in c["skills"]])
        print("\nSIGNALS:")
        print(c["redrob_signals"])
        break