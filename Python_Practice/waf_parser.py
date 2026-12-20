import json  # normally this goes at the very top of the file

def count_blocked(path):
    counts = {}
    skipped = 0
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) < 6:
                skipped += 1
                continue
            action = parts[2]
            rule = parts[3]
            if action == "BLOCK":
                counts[rule] = counts.get(rule, 0) + 1
    return counts, skipped

counts, skipped = count_blocked("waf_sample.log")

report = {
    "source_file": "waf_sample.log",
    "total_blocked": sum(counts.values()),
    "skipped_lines": skipped,
    "blocked_by_rule": counts,
}

with open("report.json", "w") as out:
    json.dump(report, out, indent=2)

print("Report written to report.json")