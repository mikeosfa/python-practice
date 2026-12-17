import sympy as sp

def part1():
    with open("day7.txt", "r") as f:
        lines = f.read().splitlines()
        locations = {}

        # Stage 1 - Store all instructions
        for line in lines:
            name, instruction = line.split(" is ")
            if name not in locations:
                locations[name] = []

            locations[name].append(instruction)

        # Stage 2 - Calculate fixed coordinates
        coordinates = {}

        for name, instructions in locations.items():
            for instruction in instructions:
                if instruction.startswith("at "):
                    x, y = instruction[3:].split(",")
                    coordinates[name] = [int(x), int(y)]

        while "SHOVEL" not in coordinates:
            previous_count = len(coordinates)

            # Stage 3 - Calculate offset coordinates
            for name, instructions in locations.items():
                for instruction in instructions:
                    if " from " in instruction:
                        offset, reference = instruction.split(" from ")
                        x, y = offset.split(",")

                        if reference in coordinates:
                            ref_x, ref_y = coordinates[reference]
                            coordinates[name] = [ref_x + int(x), ref_y + int(y)]

            # Stage 4 - Calculate midpoint coordinates
            for name, instructions in locations.items():
                for instruction in instructions:
                    if instruction.startswith("between "):
                        first, second = instruction[8:].split(" and ")

                        if first in coordinates and second in coordinates:
                            x1, y1 = coordinates[first]
                            x2, y2 = coordinates[second]

                            coordinates[name] = [(x1 + x2) / 2, (y1 + y2) / 2]

            if len(coordinates) == previous_count:
                break

        if "SHOVEL" in coordinates:
            print(f"Part 1: {coordinates['SHOVEL'][0]:.0f},{coordinates['SHOVEL'][1]:.0f}")
        else:
            print("Shovel not found")


def part2():
    with open("day7.txt", "r") as f:
        lines = f.read().splitlines()

    result = []

    # Calculate x and then y
    for axis in range(2):
        equations = []

        for line in lines:
            name, instruction = line.split(" is ")

            if instruction.startswith("at "):
                values = instruction[3:].split(",")
                equations.append(sp.Eq(sp.Symbol(name), int(values[axis])))

            elif " from " in instruction:
                offset, reference = instruction.split(" from ")
                values = offset.split(",")
                equations.append(sp.Eq(sp.Symbol(name), sp.Symbol(reference) + int(values[axis])))

            elif instruction.startswith("between "):
                first, second = instruction[8:].split(" and ")
                equations.append(sp.Eq(2 * sp.Symbol(name), sp.Symbol(first) + sp.Symbol(second)))

        # Collect all location names
        symbols = set()

        for equation in equations:
            symbols.update(equation.free_symbols)

        symbols = sorted(symbols, key=str)

        # Solve simultaneous equations
        solution = sp.linsolve(equations, symbols)

        values = list(solution)[0]
        position = symbols.index(sp.Symbol("X"))

        result.append(values[position])

    print(f"Part 2: {result[0]},{result[1]}")


part2()