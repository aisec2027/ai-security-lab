with open("waf_sample.log") as f:
    for line in f:
        if "BLOCK" in line:
            print(line.strip())