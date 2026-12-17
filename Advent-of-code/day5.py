def press_button(value, button):
        if button.isdigit():
            return int(str(value) + button)
        if "*" in button:
            return value * int(button[1:])

        if "/" in button:
            return value // int(button[1:])
        if "->" in button:
            a, b = button.split("->")
            return int(str(value).replace(a, b))
        if button == "oct":
            return int(oct(value)[2:])
        if button == "bksp":
            return value // 10

def part1():
    with open("day5.txt", "r") as f:
        raw_input = f.read()

    
    numbers = {0}
    total = {0}

    buttons = raw_input.replace("[", "").replace("]", "").split()
    print(raw_input)
    print(buttons)
    for round_number in range(3):
        new_numbers = set()

        for value in numbers:
            for button in buttons:
                new_numbers.add(press_button(value, button))

        total.update(new_numbers)
        numbers = new_numbers

        print(round_number + 1, numbers)

    print(sum(total))

def part2():
    with open("day5.txt", "r") as f:
        raw_input = f.read()

    
    numbers = {0}
    total = {0}

    buttons = raw_input.replace("[", "").replace("]", "").split()
    print(raw_input)
    print(buttons)
    while True:
        previous_count = len(total)
        new_numbers = set()

        for value in numbers:
            for button in buttons:
                result = press_button(value, button)

                if result > 9999:
                    result = value

                new_numbers.add(result)
        total.update(new_numbers)
        numbers = new_numbers
        if previous_count == len(total):
            break

        print(len(total))

    print(sum(total))
part2()
    