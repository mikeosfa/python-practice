from collections import deque
import heapq

movements = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0)
}

def get_neighbours(region, x, y):

    neighbours = []
    region_width = len(region[0])
    region_depth = len(region)

    for change_x, change_y in movements.values():

        new_x = x + change_x
        new_y = y + change_y

        if (0 <= new_x < region_width
                and 0 <= new_y < region_depth
                and region[new_y][new_x] != "#"):

            neighbours.append((new_x, new_y))

    return neighbours

def shortest_path(region, x, y):

    visited = {(x, y)}
    to_visit = [(x, y, 0)]

    while to_visit:

        x, y, distance = to_visit.pop(0)

        if region[y][x] == "S":
            return distance

        new_vals = get_neighbours(region, x, y)

        for nx, ny in new_vals:
            if (nx, ny) not in visited:
                visited.add((nx, ny))
                to_visit.append((nx, ny, distance + 1))

    return None
def broadcast(region, positions, direction):

    new_positions = []

    change_x, change_y = movements[direction]

    for x, y in positions:
        new_x = x + change_x
        new_y = y + change_y

        if (new_x, new_y) in get_neighbours(region, x, y):
            new_positions.append((new_x, new_y))
        else:
            new_positions.append((x, y))
    return tuple(new_positions)

def all_in_shelters(region, positions):
    all_in = True

    for x, y in positions:
        if region[y][x] != "S":
            all_in = False

    return all_in

def heuristic(distance_map, positions):

    distances = []

    for x, y in positions:
        distance = distance_map[(x, y)]
        distances.append(distance)

    return max(distances)

def shortest_group_path(region, positions):

    visited = {positions}

    to_visit = deque([(positions, 0)])

    while to_visit:

        positions, distance = to_visit.popleft()

        if all_in_shelters(region, positions):
            print("States discovered:", len(visited))
            print("States remaining in queue:", len(to_visit))
            return distance

        for direction in movements:
            new_positions = broadcast(region, positions, direction)

            if new_positions not in visited:
                visited.add(new_positions)
                to_visit.append((new_positions, distance + 1))

    return None

def shortest_group_path_astar(region, positions):

    visited = {positions: 0}

    to_visit = []

    distance_map = build_distances(region)

    priority = heuristic(distance_map, positions)

    heapq.heappush(to_visit, (priority, 0, positions))

    processed = 0

    while to_visit:

        priority, distance, positions = heapq.heappop(to_visit)

        if distance > visited[positions]:
            continue

        processed += 1

        if processed % 100000 == 0:
            print("Processed:", processed,
                  "Discovered:", len(visited),
                  "Priority:", priority,
                  "Queue:", len(to_visit))

        if all_in_shelters(region, positions):
            print("States discovered:", len(visited))
            print("States remaining in queue:", len(to_visit))
            return distance

        for direction in movements:
            new_positions = broadcast(region, positions, direction)
            new_distance = distance + 1

            if (new_positions not in visited
                    or new_distance < visited[new_positions]):

                visited[new_positions] = new_distance

                new_priority = new_distance + heuristic(distance_map, new_positions)

                heapq.heappush(to_visit, (new_priority, new_distance, new_positions))

    return None

def build_distances(region):

    distances = {}
    to_visit = deque()

    for y, line in enumerate(region):
        for x, char in enumerate(line):

            if char == "S":
                distances[(x, y)] = 0
                to_visit.append((x, y, 0))

    while to_visit:

        x, y, distance = to_visit.popleft()

        new_vals = get_neighbours(region, x, y)

        for nx, ny in new_vals:

            if (nx, ny) not in distances:
                distances[(nx, ny)] = distance + 1
                to_visit.append((nx, ny, distance + 1))

    return distances

def part1():
    with open("day10.txt", "r") as f:
        regions = f.read().strip().split("\n\n")
    grand_total = 1
    for region in regions:

        region = region.splitlines()

        coordinates = []
        shelters = []
        region_total = 0

        for y, line in enumerate(region):
            for x, char in enumerate(line):
                if char == "@":
                    coordinates.append((x, y))
                elif char == "S":
                    shelters.append((x,y))

        for paths in coordinates:
            (x, y) = paths
            total = shortest_path(region, x, y)
            
            region_total = region_total + total
        print (region_total)
        grand_total = grand_total * region_total
    print(grand_total)

def part2():

    with open("day10.txt", "r") as f:
        regions = f.read().strip().split("\n\n")

    grand_total = 1
    totals = []

    for each_region in range(len(regions)):
        region = regions[each_region].splitlines()

        coordinates = []

        for y, line in enumerate(region):
            for x, char in enumerate(line):
                if char == "@":
                    coordinates.append((x, y))

        positions = tuple(coordinates)

        print("Region:", each_region + 1)
        print("Robots:", len(positions))
        print("Individual distances:",
            [shortest_path(region, x, y) for x, y in positions])

        total = shortest_group_path_astar(region, positions)
        print(total)
        totals.append(total)

    for total in totals:
        grand_total = grand_total * total

    print(grand_total)


part2()


part2()