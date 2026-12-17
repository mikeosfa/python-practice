import math
def part1():
    with open("day6.txt", "r") as f:
        lines = f.read().splitlines()
        connections = {}
        corners = []
        for line in lines:
            first, others = order_lines(line)

            # Forward connections
            if first not in connections:
                connections[first] = set()

            connections[first].update(others)

            # Reverse connections
            for number in others:
                if number not in connections:
                    connections[number] = set()

                connections[number].add(first)
        for light, neighbours in connections.items():
            #print(light, len(neighbours))
            if len(neighbours) == 2:
                corners.append(light)
        width = math.isqrt(len(connections))
        print(f"grid size = {width} x {width} with corners at {corners[0]}, {corners[1]}, {corners[2]}, {corners[3]}")

        # Explore from the first corner
        candidates = set(connections)
        for start in corners:
            current = {start}
            visited = {start}
            distance = width - 1

            for step in range(distance):
                new_lights = set()

                for light in current:
                    new_lights.update(connections[light])

                new_lights = new_lights - visited
                visited.update(new_lights)
                current = new_lights

            candidates = candidates & current
        print(f"Centre light = {list(candidates)[0]}")
        d1 = find_distance(connections, 2026, 1)
        d2 = find_distance(connections, 2026, 2)
        d3 = find_distance(connections, 2026, 3)
        for corner in corners:
            print(
                corner,
                find_distance(connections, corner, 1),
                find_distance(connections, corner, 2),
                find_distance(connections, corner, 3),
                find_distance(connections, corner, 2026)
            )
        for x in range(47 - d1, 47 + d1 + 1):
            for y in range(30 - d1, 30 + d1 + 1):

                if abs(x - 47) + abs(y - 30) != d1:
                    continue

                if abs(x - 29) + abs(y - 59) != d2:
                    continue

                if abs(x - 56) + abs(y - 35) != d3:
                    continue

                print(f"Possible coordinates: {x},{y}")

        print(d1, d2, d3)


def order_lines(line):
    first, others = line.split("-")
    return int(first), [int(number) for number in others.split(",")]

def find_distance(connections, start, target):
    current = {start}
    visited = {start}
    distance = 0

    while target not in current:
        new_lights = set()

        for light in current:
            new_lights.update(connections[light])

        new_lights = new_lights - visited
        visited.update(new_lights)
        current = new_lights
        distance += 1

    return distance

part1()