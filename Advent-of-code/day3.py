with open("list.txt", "r") as f:
    forest = f.read().splitlines()

tree_count = 0
for row, line in enumerate(forest):
    for col,tree in enumerate(line):
        if tree == "#":
            next_tree = (line.find("#", col + 1))
            if next_tree == -1:
                continue
            distance = next_tree - col
            if row + distance >= len(forest):
                continue
            if forest[row+distance][col] == "#" and forest[row+distance][col+distance] == "#":
                tree_count += 1

print(tree_count)