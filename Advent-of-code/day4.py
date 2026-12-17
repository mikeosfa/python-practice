def part1():
    with open("day4.txt", "r") as f:
        barcodes = f.read().splitlines()

    total = 0

    for barcode in barcodes:
        for length in range(1, len(barcode) + 1):
            instructions = ["?"] * length
            valid = True

            for i, colour in enumerate(barcode):
                if colour == "?":
                    continue

                position = i % length

                if instructions[position] == "?":
                    instructions[position] = colour
                elif instructions[position] != colour:
                    valid = False
                    break

            if valid:
                total += length
                break

    print(total)

def part2():
    with open("day4.txt", "r") as f:
        barcode = "".join(f.read().splitlines())

    for length in range(1, len(barcode) + 1):
        instructions = ["?"] * length
        valid = True

        for i, colour in enumerate(barcode):
            if colour == "?":
                continue

            position = i % length

            if instructions[position] == "?":
                instructions[position] = colour
            elif instructions[position] != colour:
                valid = False
                break

        if valid:
            print(length)
            break

part2()