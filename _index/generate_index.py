import os
import json
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_DIR = os.path.join(BASE_DIR, '_index')
os.makedirs(INDEX_DIR, exist_ok=True)

skills = []

for root, dirs, files in os.walk(BASE_DIR):
    if '_index' in root or '_shared' in root:
        continue
    if 'skill.meta.json' in files:
        with open(os.path.join(root, 'skill.meta.json'), 'r') as f:
            try:
                data = json.load(f)
                data['path'] = os.path.relpath(root, BASE_DIR)
                skills.append(data)
            except Exception as e:
                print(f"Error loading {os.path.join(root, 'skill.meta.json')}: {e}")

# 1. skills.json
with open(os.path.join(INDEX_DIR, 'skills.json'), 'w') as f:
    json.dump({"skills": skills}, f, indent=2)

# 2. skills-by-tier.md
tiers = defaultdict(list)
for s in skills:
    tiers[s.get('tier', 'unknown')].append(s)

with open(os.path.join(INDEX_DIR, 'skills-by-tier.md'), 'w') as f:
    f.write("# Skills by Tier\n\n")
    for tier in sorted(tiers.keys()):
        f.write(f"## {tier.capitalize()}\n")
        for s in sorted(tiers[tier], key=lambda x: x['slug']):
            f.write(f"- **{s['slug']}** ({s['domain']}) - Path: `{s['path']}`\n")
        f.write("\n")

# 3. skills-agent-map.md
agents = defaultdict(list)
for s in skills:
    for a in s.get('agents', []):
        agents[a].append(s)

with open(os.path.join(INDEX_DIR, 'skills-agent-map.md'), 'w') as f:
    f.write("# Skills by Agent Map\n\n")
    for agent in sorted(agents.keys()):
        f.write(f"## {agent}\n")
        for s in sorted(agents[agent], key=lambda x: x['slug']):
            f.write(f"- **{s['slug']}** ({s['tier']} | {s['domain']}) - Path: `{s['path']}`\n")
        f.write("\n")

print("Generated indexes successfully.")
