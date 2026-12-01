from collections import Counter

with open(0) as f:
    data = list(map(int, f.read().splitlines()))
    counts = [
        id for id, _ in sorted(Counter(data).items(), key=lambda x: x[1], reverse=True)
    ]
    ans = counts[0] * counts[1] * counts[2]

    print(f"Answer: {ans}")
