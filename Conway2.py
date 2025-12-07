import tkinter as tk
from tkinter import ttk
import random

# =============================
# FUNCTIONAL PARADIGM
# =============================
# Key concepts: Pure functions, no state mutation, RECURSION (no loops!),
# higher-order functions, immutability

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


# =============================
# IMPERATIVE PARADIGM
# =============================
# Key concepts: State mutation, loops (while/for),
# step-by-step instructions, assignments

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



# =============================
# UTILITY FUNCTIONS
# =============================
def generate_random_grid(rows=10, cols=10, density=0.3):
    """Generate initial random grid"""
    return [
        [1 if random.random() < density else 0 for _ in range(cols)]
        for _ in range(rows)
    ]


def grid_to_string(grid):
    """Convert grid to readable string format"""
    # Changed symbols: ● for alive, ○ for dead
    return '\n'.join(
        ' '.join('●' if cell else '○' for cell in row)
        for row in grid
    )


def format_generation_output(generations_list):
    """Format all generations for display"""
    output = []
    for gen_num, grid in enumerate(generations_list):
        output.append(f"Generation {gen_num}:")
        output.append(grid_to_string(grid))
        output.append("")
    return '\n'.join(output)


# =============================
# GUI IMPLEMENTATION
# =============================
def run_simulation():
    """Main simulation runner"""
    mode = mode_choice.get()
    try:
        generations = int(generation_entry.get())
        rows = int(rows_entry.get())
        cols = int(cols_entry.get())
        density = float(density_entry.get())
    except ValueError:
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, "Error: Please enter valid numbers!")
        return

    # Generate initial grid
    initial_grid = generate_random_grid(rows, cols, density)

    # Clear output
    output_text.delete(1.0, tk.END)

    # Run simulation based on selected paradigm
    if mode == "Functional":
        output_text.insert(tk.END, "=== FUNCTIONAL PARADIGM ===\n")
        output_text.insert(tk.END, "Using: Pure functions, immutability, recursion\n\n")
        history = evolve_generations_functional(initial_grid, generations)
    else:  # Imperative
        output_text.insert(tk.END, "=== IMPERATIVE PARADIGM ===\n")
        output_text.insert(tk.END, "Using: Loops, state mutation, step-by-step\n\n")
        history = evolve_generations_imperative(initial_grid, generations)

    # Display results
    output = format_generation_output(history)
    output_text.insert(tk.END, output)

    # Show statistics
    alive_counts = [sum(sum(row) for row in grid) for grid in history]
    output_text.insert(tk.END, f"\n--- Statistics ---\n")
    output_text.insert(tk.END, f"Alive cells per generation: {alive_counts}\n")


# =============================
# TKINTER GUI SETUP
# =============================

root = tk.Tk()
root.title("Conway's Game of Life - Paradigm Comparison")
root.geometry("700x700")

# Pastel color scheme
root.configure(bg='#f0f7ff')  # Light pastel blue background

# Title
title_label = tk.Label(
    root,
    text="Conway's Game of Life",
    font=("Arial", 16, "bold"),
    bg='#f0f7ff',
    fg='#5d7b93'  # Pastel blue text
)
title_label.pack(pady=10)

# Control frame
control_frame = tk.Frame(root, bg='#f0f7ff')
control_frame.pack(pady=10)

# Pastel style for labels
label_style = {"font": ("Arial", 11), "bg": '#f0f7ff', "fg": '#7a9eb1'}

# Mode selection
tk.Label(control_frame, **label_style, text="Paradigm:").grid(row=0, column=0, padx=5, sticky='e', pady=3)
mode_choice = ttk.Combobox(control_frame, values=["Functional", "Imperative"], width=15)
mode_choice.current(0)
mode_choice.grid(row=0, column=1, padx=5, pady=3)

# Grid dimensions
tk.Label(control_frame, **label_style, text="Rows:").grid(row=1, column=0, padx=5, sticky='e', pady=3)
rows_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
rows_entry.insert(0, "10")
rows_entry.grid(row=1, column=1, padx=5, pady=3)

tk.Label(control_frame, **label_style, text="Columns:").grid(row=2, column=0, padx=5, sticky='e', pady=3)
cols_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
cols_entry.insert(0, "10")
cols_entry.grid(row=2, column=1, padx=5, pady=3)

# Density
tk.Label(control_frame, **label_style, text="Density (0-1):").grid(row=3, column=0, padx=5, sticky='e', pady=3)
density_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
density_entry.insert(0, "0.3")
density_entry.grid(row=3, column=1, padx=5, pady=3)

# Generations
tk.Label(control_frame, **label_style, text="Generations:").grid(row=4, column=0, padx=5, sticky='e', pady=3)
generation_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
generation_entry.insert(0, "5")
generation_entry.grid(row=4, column=1, padx=5, pady=3)

# Run button with pastel colors
run_button = tk.Button(
    root,
    text="▶ Run Simulation",
    command=run_simulation,
    bg="#a8d5e2",  # Pastel blue
    fg="#2c3e50",  # Dark blue text
    font=("Arial", 12, "bold"),
    padx=20,
    pady=5,
    relief=tk.FLAT,
    activebackground="#b8e5f2",
    activeforeground="#2c3e50"
)
run_button.pack(pady=15)

# Output display
output_frame = tk.Frame(root, bg='#f0f7ff')
output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

scrollbar = tk.Scrollbar(output_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output_text = tk.Text(
    output_frame,
    height=30,
    width=80,
    font=("Courier", 10),
    yscrollcommand=scrollbar.set,
    bg='#ffffff',  # White background for text
    fg='#5d7b93',  # Pastel blue text
    insertbackground='#a8d5e2'  # Pastel blue cursor
)
output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=output_text.yview)

# Info label with new symbols
info_label = tk.Label(
    root,
    text="● = alive cell  ○ = dead cell",
    font=("Arial", 9),
    bg='#f0f7ff',
    fg='#7a9eb1'
)
info_label.pack(pady=5)

root.mainloop()