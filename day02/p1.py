with open(0) as f:
    data = f.read().replace("\n", "")

    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    ans, pos = 0, "r"

    for ins in data:
        dist = 0

        if waypoints[pos] < waypoints[ins]:
            dist = waypoints[ins] - waypoints[pos]
        else:
            dist = 6 - waypoints[pos] + waypoints[ins]

        ans += dist
        pos = ins

    print(f"Answer: {ans}")
