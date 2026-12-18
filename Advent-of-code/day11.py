import operator

operations = {
    "+": operator.add,
    "-": operator.sub,
    "<": operator.lt,
    ">": operator.gt
}

def execute_instruction(acc, line):
    parts = line.split()[2:]

    contains_if = len(parts) > 3

    if contains_if:
        if not operations[parts[5]](acc, int(parts[6])):
            return acc
        

    symbol = parts[1]
    acc_position = parts.index("acc")

    if acc_position == 0:
        sum_value = int(parts[2])
        answer = operations[symbol](acc, sum_value)
    else:
        sum_value = int(parts[0])
        answer = operations[symbol](sum_value, acc)

    return answer
    
def reverse_instruction(acc, line):
    parts = line.split()[2:]

    symbol = parts[1]

    if symbol == "+":
        candidate = acc - int(parts[2])
    else:
        candidate = int(parts[0]) - acc

    # New code starts here
    candidates = {candidate}

    if len(parts) > 3:
        candidates.add(acc)

    valid_candidates = set()
    for value in candidates:
        if execute_instruction(value, line) == acc:
            valid_candidates.add(value)

    return valid_candidates

def reverse_interval(low, high, line):
    parts = line.split()[2:]
    symbol = parts[1]

    # Reverse the arithmetic operation
    if symbol == "+":
        number = int(parts[2])
        new_low = low - number
        new_high = high - number
    else:
        number = int(parts[0])
        new_low = number - high
        new_high = number - low

    # Unconditional instruction
    if len(parts) == 3:
        return [(new_low, new_high)]

    # Conditional instruction
    comparison = parts[5]
    threshold = int(parts[6])

    if comparison == "<":
        # Condition true: arithmetic performed
        performed = (new_low, min(new_high, threshold - 1))

        # Condition false: accumulator unchanged
        skipped = (max(low, threshold), high)

    else:
        # Condition true: arithmetic performed
        performed = (max(new_low, threshold + 1), new_high)

        # Condition false: accumulator unchanged
        skipped = (low, min(high, threshold))

    results = []

    for start, end in [performed, skipped]:
        if start <= end:
            results.append((start, end))

    return results

def merge_intervals(intervals):

    if not intervals:
        return []

    intervals = sorted(intervals)

    merged = [intervals[0]]

    for low, high in intervals[1:]:

        last_low, last_high = merged[-1]

        if low <= last_high + 1:
            merged[-1] = (last_low, max(last_high, high))
        else:
            merged.append((low, high))

    return merged

def part1():
    with open("day11.txt","r") as f:
        instructions = f.read().splitlines()
    acc = 2026
    for line in instructions:
        location_id = execute_instruction(acc,line)
        acc = location_id
    print(acc)
    
def part2():

    with open("day11.txt", "r") as f:
        instructions = f.read().splitlines()

    intervals = [(2026, 2026)]

    for line in reversed(instructions):

        new_intervals = []

        for low, high in intervals:
            new_intervals.extend(
                reverse_interval(low, high, line)
            )

        intervals = merge_intervals(new_intervals)

        count = sum(high - low + 1 for low, high in intervals)

        print(line,
              "Intervals:", len(intervals),
              "Candidates:", count)

    total = sum(high - low + 1 for low, high in intervals)

    print("Total:", total)


part2()
