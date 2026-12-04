def get_min_cost(barcode):
    n = len(barcode)

    def is_compatible(k):
        barcode_list = list(barcode)

        for i in range(n):
            ref = barcode_list[i % k]
            curr = barcode_list[i]

            # wildcard can match anything
            if curr == "?":
                continue

            if ref != "?" and curr != ref:
                return False

            # this wildcard position is now filled with curr so that we can detect future incompatibilities
            barcode_list[i % k] = curr

        return True

    for k in range(1, n):
        if is_compatible(k):
            return k

    return n


with open(0) as f:
    data = f.read().splitlines()
    ans = 0

    for barcode in data:
        ans += get_min_cost(barcode)

    print(f"Answer: {ans}")
