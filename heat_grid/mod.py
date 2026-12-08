def count_grid(points, cell=10):
    grid = {}
    for x, y in points:
        k = (x // cell, y // cell); grid[k] = grid.get(k, 0) + 1
    return grid
