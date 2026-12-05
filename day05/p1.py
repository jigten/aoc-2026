def press(b, value):
    if len(b) == 1:
        value *= 10
        return value + int(b)
    elif len(b) == 2:
        if b[0] == "*":
            return value * int(b[1])
        else:
            return value // int(b[1])
    elif "->" in b:
        val_str = str(value)
        return int(val_str.replace(b[0], b[3]))
    elif b == "oct":
        return int(f"{value:o}")

    return value // 10


with open(0) as f:
    data = f.read().split()
    buttons = [b[1:-1] for b in data]

    seen = {0}
    frontier = {0}

    for _ in range(3):
        frontier = {press(b, value) for value in frontier for b in buttons}
        seen |= frontier

    print(f"Answer: {sum(seen)}")
