from collections import Counter

waypoints = "roygbv"
n = len(waypoints)


def find_distance(program):
    ans, pos = 0, "r"

    for ins in program:
        dist = 0
        a, b = waypoints.index(pos), waypoints.index(ins)

        if a < b:
            dist = b - a
        else:
            dist = 6 - a + b

        ans += dist
        pos = ins

    return ans


def get_best_program(data):
    # greedy, always choose the best waypoint from available
    counts = Counter(data)
    curr = "r"
    program = ""

    for _ in range(len(data)):
        pos = waypoints.index(curr)

        for i in ((pos - i) % n for i in range(n)):
            if counts[waypoints[i]]:
                counts[waypoints[i]] -= 1
                program += waypoints[i]
                break

    return program


with open(0) as f:
    data = f.read().replace("\n", "")

    program = get_best_program(data)
    ans = find_distance(program)

    print(f"Answer: {ans}")
