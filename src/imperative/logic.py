def count_live_neighbors_imperative(grid, x, y):
    """
    Imperative style: explicit loops and accumulator pattern
    Step-by-step instructions
    """
    count = 0  # Mutable state
    rows = len(grid)
    cols = len(grid[0])

    # Explicit nested loops
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue  # Skip center cell

            nx, ny = x + dx, y + dy

            # Bounds checking
            if 0 <= nx < rows and 0 <= ny < cols:
                count += grid[nx][ny]  # Accumulating

    return count


def apply_rules_imperative(grid, new_grid, i, j):
    """
    Imperative style: modifies new_grid in place
    Uses explicit if-else statements
    """
    live_neighbors = count_live_neighbors_imperative(grid, i, j)
    current_state = grid[i][j]

    # Explicit conditional logic
    if current_state == 1:
        # Living cell
        if live_neighbors == 2 or live_neighbors == 3:
            new_grid[i][j] = 1  # Survives
        else:
            new_grid[i][j] = 0  # Dies
    else:
        # Dead cell
        if live_neighbors == 3:
            new_grid[i][j] = 1  # Becomes alive
        else:
            new_grid[i][j] = 0  # Stays dead


def next_generation_imperative(grid):
    """
    Imperative approach: explicit loops, state mutation
    Step-by-step transformation
    """
    rows = len(grid)
    cols = len(grid[0])

    # Create new grid - explicit initialization
    new_grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(0)
        new_grid.append(row)

    # Update each cell - explicit iteration
    for i in range(rows):
        for j in range(cols):
            apply_rules_imperative(grid, new_grid, i, j)

    return new_grid


def evolve_generations_imperative(grid, n):
    """
    Imperative style: while loop with counter
    Mutates history list step by step
    """
    history = [grid]
    current_grid = grid
    generation = 0

    # While loop - typical imperative control structure
    while generation < n:
        current_grid = next_generation_imperative(current_grid)
        history.append(current_grid)
        generation += 1  # Mutation of counter

    return history
