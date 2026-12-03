with open(0) as f:
    data = f.read().splitlines()
    rows, cols = len(data), len(data[0])
    ans = 0
    tree_pos = set()

    for r, row in enumerate(data):
        for c, pos in enumerate(row):
            if pos == "#":
                tree_pos.add((r, c))

    for r, c in tree_pos:
        for nc in range(c + 1, cols):
            if (r, nc) in tree_pos:
                length = nc - c
                if (r + length, c) in tree_pos and (r + length, c + length) in tree_pos:
                    ans += 1

    print(f"Answer: {ans}")
