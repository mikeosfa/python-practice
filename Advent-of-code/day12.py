from collections import deque
import heapq

def recursive(block):
    builder = block[0]
    recursive = block[1:20]
    mundane = block[20:39]
    room_name = builder[6]

    return room_name, recursive, mundane

def doorway_distances(grid):
    size = len(grid)
    middle = size // 2
    distances = {}

    doors = {
        "N": (0, middle),
        "S": (size - 1, middle),
        "W": (middle, 0),
        "E": (middle, size - 1)
    }

    for start_name, start in doors.items():

        queue = deque([start])
        visited = {start: 0}

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        while queue:
            row, col = queue.popleft()

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if 0 <= nr < size and 0 <= nc < size:
                    if grid[nr][nc] == ".":
                        if (nr, nc) not in visited:
                            visited[(nr, nc)] = visited[(row, col)] + 1
                            queue.append((nr, nc))
        

        for name, position in doors.items():
            if name != start_name and position in visited:
                distances[(start_name, name)] = visited[position]

    return distances

def build_graph(template, room_distances):
    graph = {}

    for row, line in enumerate(template):
        for col, room_name in enumerate(line):
            distances = room_distances[room_name]

            for (start, end), distance in distances.items():
                start_node = (row, col, start)
                end_node = (row, col, end)

                if start_node not in graph:
                    graph[start_node] = {}

                graph[start_node][end_node] = distance
    movements = {
        "N": (-1, 0, "S"),
        "S": (1, 0, "N"),
        "W": (0, -1, "E"),
        "E": (0, 1, "W")
    }

    for node in graph:
        row, col, door = node

        dr, dc, opposite = movements[door]

        neighbour = (row + dr, col + dc, opposite)

        if neighbour in graph:
            graph[node][neighbour] = 1
    return graph

def dijkstra(graph, start):
    queue = [(0, start)]
    visited = {start: 0}
    while queue:
        distance, node = heapq.heappop(queue)

        if distance > visited[node]:
            continue
        for neighbour, cost in graph[node].items():
            new_distance = distance + cost
            if neighbour not in visited or new_distance < visited[neighbour]:
                visited[neighbour] = new_distance
                heapq.heappush(queue, (new_distance, neighbour))
    return visited

def external_doors(graph, size):
    doors = []

    for node in graph:
        row, col, door = node

        if (
            (row == 0 and door == "N")
            or (row == size - 1 and door == "S")
            or (col == 0 and door == "W")
            or (col == size - 1 and door == "E")
        ):
            doors.append(node)

    return doors

def recursive_distances(graph, size):
    doors = external_doors(graph, size)
    distances = {}

    for start in doors:
        visited = dijkstra(graph, start)
        for end in doors:
            if end != start and end in visited:
                distances[(start[2], end[2])] = visited[end]
    return distances

    


def part1():
    with open("day12.txt","r") as f:
        lines = [line.strip() for line in f if line.strip()]
    recursive_rooms = {}
    mundane_rooms = {}

    for i in range(0, len(lines), 39):
        
        block = lines[i:i+39]
        room_name, recursive_grid, mundane_grid = recursive(block)
        recursive_rooms[room_name] = recursive_grid
        mundane_rooms[room_name] = mundane_grid
        
        

    print(len(recursive_rooms))
    print(len(mundane_rooms))
    print(len(recursive_rooms["T"]))
    print(len(mundane_rooms["T"]))
    room_distances = {}

    for room_name, grid in mundane_rooms.items():
        room_distances[room_name] = doorway_distances(grid)

    for level in range(1, 10):
        new_room_distances = {}

        for room_name, template in recursive_rooms.items():
            graph = build_graph(template, room_distances)

            doors = external_doors(graph, 19)

            assert all(
                door in [(0, 9, "N"), (9, 0, "W"),
                         (9, 18, "E"), (18, 9, "S")]
                for door in doors
            )

            new_room_distances[room_name] = recursive_distances(graph, 19)

        room_distances = new_room_distances

        print(level, room_distances["T"])

part1()