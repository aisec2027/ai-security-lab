with open("waf_sample.log") as f:
    for line in f:
        parts = line.split()
        action = parts[2]
        rule = parts[3]
        ip = parts[4]
        if "BLOCK" in action:
            print(action, rule, ip)