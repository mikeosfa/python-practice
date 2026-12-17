def part1():
    with open("list.txt", "r") as f:
        forest = f.read().splitlines()

    tree_count = 0
    for row, line in enumerate(forest):
        for col,tree in enumerate(line):
            if tree == "#":
                next_tree = (line.find("#", col + 1))
                while next_tree != -1:
                    distance = next_tree - col
                    if row + distance >= len(forest):
                        break
                    if forest[row+distance][col] == "#" and forest[row+distance][col+distance] == "#":
                        tree_count += 1
                    next_tree = (line.find("#", next_tree + 1))

    print(tree_count)

# Part 2
def part2():
    with open("list.txt", "r") as f:
        forest = f.read().splitlines()

    tree_count = 0
    trees = []
    squares = set()
    for row, line in enumerate(forest):
        for col,tree in enumerate(line):
            if tree == "#":
                trees.append((row, col))

    for i, tree_a in enumerate(trees):
        for j, tree_b in enumerate(trees):
            if i >= j:
                continue
            row_a, col_a = tree_a
            row_b, col_b = tree_b
            row_distance = row_b - row_a
            col_distance = col_b - col_a
            row_c = row_b + col_distance
            col_c = col_b - row_distance

            row_d = row_a + col_distance
            col_d = col_a - row_distance

            if(row_c, col_c) in trees and (row_d, col_d) in trees:
                square = [tree_a, tree_b, (row_c, col_c), (row_d, col_d)]
                square = sorted(square)
                square = tuple(square)
                squares.add(square)

    print(len(squares))
part2()