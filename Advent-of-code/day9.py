import copy

shapes = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"}
}

movements = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0)
}

def read_board():
    with open("day9.txt", "r") as f:
        instructions = [list(line) for line in f.read().splitlines()]

    return instructions


def repair_board(instructions):

    while True:
        before = sum(line.count(".") for line in instructions)

        for y, line in enumerate(instructions):
            for x, char in enumerate(line):
                if char == ".":
                    up = True
                    down = True
                    left = True
                    right = True

                    # Check possible connections
                    if y == 0 or instructions[y-1][x] not in "|F7.":
                        up = False

                    if y == len(instructions) - 1 or instructions[y+1][x] not in "|LJ.":
                        down = False

                    if x == 0 or instructions[y][x-1] not in "-FL.":
                        left = False

                    if x == len(line) - 1 or instructions[y][x+1] not in "-7J.":
                        right = False

                    # Check mandatory connections
                    must_up = False
                    must_down = False
                    must_left = False
                    must_right = False

                    if y > 0 and instructions[y-1][x] in "|F7":
                        must_up = True

                    if y < len(instructions) - 1 and instructions[y+1][x] in "|LJ":
                        must_down = True

                    if x > 0 and instructions[y][x-1] in "-FL":
                        must_left = True

                    if x < len(line) - 1 and instructions[y][x+1] in "-7J":
                        must_right = True

                    must_count = must_up + must_down + must_left + must_right

                    if must_count == 2:
                        up = must_up
                        down = must_down
                        left = must_left
                        right = must_right

                    # Determine shape
                    if not up and not left and down and right:
                        instructions[y][x] = "F"

                    elif not up and not right and down and left:
                        instructions[y][x] = "7"

                    elif not down and not left and up and right:
                        instructions[y][x] = "L"

                    elif not down and not right and up and left:
                        instructions[y][x] = "J"

                    elif up and down and not left and not right:
                        instructions[y][x] = "|"

                    elif left and right and not up and not down:
                        instructions[y][x] = "-"

        after = sum(line.count(".") for line in instructions)

        if before == after:
            break

    return instructions


def calculate_print_time(instructions):

    print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    total = 0

    for y, line in enumerate(instructions):
        for x, char in enumerate(line):
            if char in print_times:
                factor = 1 + y + (1000 * x)
                total = total + (factor * print_times[char])

    return total

def possible_shapes(instructions, x, y):

    possible = {"up", "down", "left", "right"}
    mandatory = set()

    # Check up
    if y == 0 or instructions[y-1][x] not in "|F7.":
        possible.discard("up")

    if y > 0 and instructions[y-1][x] in "|F7":
        mandatory.add("up")

    # Check down
    if y == len(instructions) - 1 or instructions[y+1][x] not in "|LJ.":
        possible.discard("down")

    if y < len(instructions) - 1 and instructions[y+1][x] in "|LJ":
        mandatory.add("down")

    # Check left
    if x == 0 or instructions[y][x-1] not in "-FL.":
        possible.discard("left")

    if x > 0 and instructions[y][x-1] in "-FL":
        mandatory.add("left")

    # Check right
    if x == len(instructions[y]) - 1 or instructions[y][x+1] not in "-7J.":
        possible.discard("right")

    if x < len(instructions[y]) - 1 and instructions[y][x+1] in "-7J":
        mandatory.add("right")

    valid_shapes = []

    for shape, directions in shapes.items():
        if directions.issubset(possible) and directions.issuperset(mandatory):
            valid_shapes.append(shape)

    return valid_shapes

def repair_board_part2(instructions):

    while True:
        before = sum(line.count(".") for line in instructions)

        for y, line in enumerate(instructions):
            for x, char in enumerate(line):
                if char == ".":

                    valid_shapes = possible_shapes(instructions, x, y)

                    if len(valid_shapes) == 0:
                        return None

                    elif len(valid_shapes) == 1:
                        instructions[y][x] = valid_shapes[0]

        after = sum(line.count(".") for line in instructions)

        if before == after:
            break

    return instructions

def get_neighbours(instructions, x, y):

    char = instructions[y][x]

    neighbours = []

    if char not in shapes:
        return neighbours

    for direction in shapes[char]:
        dx, dy = movements[direction]

        new_x = x + dx
        new_y = y + dy

        neighbours.append((new_x, new_y))

    return neighbours

def follow_circuit(instructions, x, y):

    visited = set()
    to_visit = [(x, y)]
    closed = True

    while to_visit:

        x, y = to_visit.pop()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for nx, ny in get_neighbours(instructions, x, y):

            # Check board boundaries
            if not (0 <= ny < len(instructions) and
                    0 <= nx < len(instructions[ny])):
                return visited, False

            # Check for damaged traces
            if instructions[ny][nx] == ".":
                closed = False
                continue

            # Check that the neighbour connects back
            if (x, y) not in get_neighbours(instructions, nx, ny):
                return visited, False

            if (nx, ny) not in visited:
                to_visit.append((nx, ny))

    return visited, closed

def has_invalid_loop(instructions):

    checked = set()

    total_traces = sum(
        char != "#"
        for line in instructions
        for char in line
    )

    for y, line in enumerate(instructions):
        for x, char in enumerate(line):

            if char in shapes and (x, y) not in checked:

                visited, closed = follow_circuit(instructions, x, y)

                checked.update(visited)

                if closed and len(visited) < total_traces:
                    return True

    return False

def find_best_tile(instructions):

    best_tile = None
    best_shapes = []

    for y, line in enumerate(instructions):
        for x, char in enumerate(line):

            if char == ".":

                valid_shapes = possible_shapes(instructions, x, y)

                if best_tile is None or len(valid_shapes) < len(best_shapes):

                    best_tile = (x, y)
                    best_shapes = valid_shapes

    return best_tile, best_shapes

def test_shape(instructions, x, y, shape):

    test_board = copy.deepcopy(instructions)

    test_board[y][x] = shape

    test_board = repair_board_part2(test_board)

    if test_board is None:
        return None

    if has_invalid_loop(test_board):
        return None

    return test_board

def eliminate_shapes(instructions, x, y):

    valid_boards = []

    for shape in possible_shapes(instructions, x, y):

        test_board = test_shape(instructions, x, y, shape)

        if test_board is not None:
            valid_boards.append(test_board)

    if len(valid_boards) == 0:
        return None

    if len(valid_boards) == 1:
        return valid_boards[0]

    return instructions

def repair_by_elimination(instructions):

    while True:

        before = sum(line.count(".") for line in instructions)

        for y in range(len(instructions)):
            for x in range(len(instructions[y])):

                if instructions[y][x] == ".":

                    instructions = eliminate_shapes(instructions, x, y)

                    if instructions is None:
                        return None

        after = sum(line.count(".") for line in instructions)

        print(f"Damaged traces: {before} -> {after}", flush=True)

        if before == after:
            break

    return instructions

def part1():

    instructions = read_board()

    instructions = repair_board(instructions)

    total = calculate_print_time(instructions)

    for line in instructions:
        print("".join(line))

    print(f"Part 1: {total}")

def part2():

    instructions = read_board()

    instructions = repair_board_part2(instructions)

    if instructions is None:
        print("Invalid board")
        return

    instructions = repair_by_elimination(instructions)

    if instructions is None:
        print("Invalid board")
        return

    remaining = sum(line.count(".") for line in instructions)

    print(f"Remaining damaged traces: {remaining}")

    total = calculate_print_time(instructions)

    print(f"Current printing time: {total}")
    visited, closed = follow_circuit(instructions, 0, 0)

    total_traces = sum(
        char != "#"
        for line in instructions
        for char in line
    )

    print(f"Connected traces: {len(visited)}")
    print(f"Total traces: {total_traces}")
    print(f"Closed circuit: {closed}")

    if closed and len(visited) == total_traces:
        print("Valid single circuit!")
    else:
        print("Invalid circuit!")

part2()