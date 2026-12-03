with open(0) as f:
    data = f.read().splitlines()
    rows, cols = len(data), len(data[0])
    ans = 0
    tree_pos = set()

    for r, row in enumerate(data):
        for c, pos in enumerate(row):
            if pos == "#":
                tree_pos.add((r, c))

    trees = list(tree_pos)

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            r1, c1 = trees[i]
            r2, c2 = trees[j]

            # Side vector between this pair of trees.
            dr, dc = r2 - r1, c2 - c1

            # Rotate the side vector 90°: (dr, dc) -> (dc, -dr)
            # sign chooses which side of the segment the square is built on.
            for sign in (1, -1):
                # Add the rotated side vector to both endpoints to get
                # the other two corners.
                r3, c3 = r1 + dc * sign, c1 - dr * sign
                r4, c4 = r2 + dc * sign, c2 - dr * sign

                if (r3, c3) in tree_pos and (r4, c4) in tree_pos:
                    ans += 1

    # Each square is found once from each of its 4 sides.
    print(f"Answer: {ans // 4}")
