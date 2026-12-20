counts = {}

with open("waf_sample.log") as f:
    for line in f:
        parts = line.split()
        action = parts[2]
        rule = parts[3]
        if action == "BLOCK":
            counts[rule] = counts.get(rule, 0) + 1

for rule, n in counts.items():
    print(rule, n)
print("Total blocked:", sum(counts.values()))