def count_neighbors_recursive(grid, x, y, positions, acc=0):
    """
    Recursive function to count neighbors - NO LOOPS!
    Similar to SumDigitsR from Section 3
    Base case: no more positions to check
    Recursive case: check current position and recurse on rest
    """
    if not positions:  # Base case: empty list
        return acc
    else:
        # Get first position (like H|T pattern matching)
        pos = positions[0]
        rest = positions[1:]  # Tail of list

        # Add current cell value to accumulator
        new_acc = acc + grid[pos[0]][pos[1]]

        # Recursive call on rest of positions (tail recursion)
        return count_neighbors_recursive(grid, x, y, rest, new_acc)


def get_neighbor_positions_recursive(x, y, rows, cols, offsets):
    """
    Recursively build list of valid neighbor positions
    Similar to building lists recursively from Section 4
    """
    if not offsets:  # Base case
        return []
    else:
        dx, dy = offsets[0]
        rest_offsets = offsets[1:]

        nx, ny = x + dx, y + dy

        # Check if position is valid
        if 0 <= nx < rows and 0 <= ny < cols:
            # Include this position and recurse
            return [(nx, ny)] + get_neighbor_positions_recursive(x, y, rows, cols, rest_offsets)
        else:
            # Skip this position and recurse
            return get_neighbor_positions_recursive(x, y, rows, cols, rest_offsets)


def count_live_neighbors_functional(grid, x, y):
    """Pure function using recursion to count neighbors"""
    rows, cols = len(grid), len(grid[0])
    offsets = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    # Get valid positions recursively
    positions = get_neighbor_positions_recursive(x, y, rows, cols, offsets)

    # Count recursively
    return count_neighbors_recursive(grid, x, y, positions, 0)


def apply_rules_functional(cell_state, live_neighbors):
    """Pure function applying Conway's rules - declarative style"""
    if cell_state == 1:
        return 1 if live_neighbors in [2, 3] else 0
    else:
        return 1 if live_neighbors == 3 else 0


def build_row_recursive(grid, row_idx, col_idx, cols):
    """
    Recursively build a single row - NO LOOPS!
    Base case: processed all columns
    Recursive case: process current column and recurse
    """
    if col_idx >= cols:  # Base case
        return []
    else:
        # Compute next state for current cell
        current_state = grid[row_idx][col_idx]
        live_neighbors = count_live_neighbors_functional(grid, row_idx, col_idx)
        new_cell = apply_rules_functional(current_state, live_neighbors)

        # Recursive call for rest of row
        return [new_cell] + build_row_recursive(grid, row_idx, col_idx + 1, cols)


def build_grid_recursive(grid, row_idx, rows, cols):
    """
    Recursively build entire new grid - NO LOOPS!
    Base case: processed all rows
    Recursive case: process current row and recurse
    """
    if row_idx >= rows:  # Base case
        return []
    else:
        # Build current row recursively
        new_row = build_row_recursive(grid, row_idx, 0, cols)

        # Recursive call for rest of rows
        return [new_row] + build_grid_recursive(grid, row_idx + 1, rows, cols)


def next_generation_functional(grid):
    """
    Pure functional approach using ONLY recursion - NO LOOPS!
    Creates new grid without mutating the original (immutability)
    Similar to recursive list functions from Section 4
    """
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    return build_grid_recursive(grid, 0, rows, cols)


def evolve_generations_recursive(grid, n, history):
    """
    Tail recursive function to evolve generations
    Using accumulator pattern (history) - Section 3 invariant programming
    Base case: n == 0
    Recursive case: compute next generation and recurse
    """
    if n == 0:  # Base case
        return history
    else:
        # Compute next generation
        next_grid = next_generation_functional(grid)

        # Tail recursive call with updated accumulator
        return evolve_generations_recursive(next_grid, n - 1, history + [next_grid])


def evolve_generations_functional(grid, n):
    """
    Wrapper function for recursive evolution
    Starts with initial grid in history
    """
    return evolve_generations_recursive(grid, n, [grid])
