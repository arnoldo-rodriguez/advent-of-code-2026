from collections import defaultdict

with open("input.txt", "r", encoding="utf-8") as f:
    crates = [int(line.strip()) for line in f]
    counts = defaultdict(int)

    for c in crates:
        counts[c] += 1

    # sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
    keys = list(sorted(counts, key=counts.get, reverse=True))

    # Part 1
    print("Part 1:")
    print(keys[0] * keys[1] * keys[2])

    # Part 2
    keys2 = list(sorted(counts, key=counts.get, reverse=False))
    print("Part 2")
    print(keys2[0] * keys2[1] * keys2[2])