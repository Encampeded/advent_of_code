type Point = tuple[int, int]

def get_squares(raw_grid: str) -> int:

    grid: list[list[str]] = [list(line) for line in raw_grid.strip().splitlines()]

    def is_tree(point: Point) -> bool:
        return (
            (0 <= point[0] < len(grid)) and
            (0 <= point[1] < len(grid)) and
            (grid[point[1]][point[0]] == "#")
        )

    count: int = 0

    trees: list[Point] = [
        (x, y)
        for y, line in enumerate(grid)
        for x, spot in enumerate(line)
        if spot == "#"
    ]

    for i, top_left in enumerate(trees):
        for bottom_left in trees[i:]:

            if top_left[1] == bottom_left[1]:
                continue

            # Replace with this for only non-rotated squares
            # if top_left[0] != bottom_left[0]:
            if top_left[0] < bottom_left[0]:
                continue

            run: int = abs(top_left[0] - bottom_left[0])
            rise: int  = bottom_left[1] - top_left[1]

            top_right:    Point = (   top_left[0] + rise,    top_left[1] + run)
            bottom_right: Point = (bottom_left[0] + rise, bottom_left[1] + run)

            if is_tree(top_right) and is_tree(bottom_right):
                count += 1

    return count

with open("input_day3.txt") as f:
    input_grid = f.read()

print(get_squares(input_grid))
