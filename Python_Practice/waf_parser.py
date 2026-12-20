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
for rule, n in counts.items():
    print(rule, n)
print("Total blocked:", sum(counts.values()), "Skipped Lines:", skipped)
