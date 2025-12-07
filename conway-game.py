import random
import tkinter as tk
from tkinter import ttk

# IMPERATIVE PARADIGM
def generate_random_grid(rows, cols, density=0.3):
    return [[1 if random.random() < density else 0 for _ in range(cols)] for _ in range(rows)]

def count_live_neighbors(grid, row, col):
    rows, cols = len(grid), len(grid[0])
    count = 0
    for i in range(-1,2):
        for j in range(-1,2):
            if i==0 and j==0:
                continue
            r, c = (row+i)%rows, (col+j)%cols  
            count += grid[r][c]
    return count

def evolve_generation_imperative(grid):
    rows, cols = len(grid), len(grid[0])
    new_grid = [[0]*cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            live_neighbors = count_live_neighbors(grid, i, j)
            if grid[i][j] == 1:
                if live_neighbors in [2,3]:
                    new_grid[i][j] = 1
            else:
                if live_neighbors == 3:
                    new_grid[i][j] = 1
    return new_grid

def evolve_generations_imperative(initial_grid, generations):
    history = [initial_grid]
    grid = initial_grid
    for _ in range(generations):
        grid = evolve_generation_imperative(grid)
        history.append(grid)
    return history

# =====================================================================================================================================

# FUNCTIONAL PARADIGM
def count_neighbors_recursive(grid, x, y, positions, acc=0):
    if not positions:
        return acc
    pos = positions[0]
    rest = positions[1:]
    return count_neighbors_recursive(grid, x, y, rest, acc + grid[pos[0]][pos[1]])

def get_neighbor_positions_recursive(x, y, rows, cols, offsets):
    if not offsets:
        return []
    dx, dy = offsets[0]
    rest_offsets = offsets[1:]
    nx, ny = x+dx, y+dy
    if 0 <= nx < rows and 0 <= ny < cols:
        return [(nx, ny)] + get_neighbor_positions_recursive(x, y, rows, cols, rest_offsets)
    else:
        return get_neighbor_positions_recursive(x, y, rows, cols, rest_offsets)

def count_live_neighbors_functional(grid, x, y):
    rows, cols = len(grid), len(grid[0])
    offsets = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    positions = get_neighbor_positions_recursive(x, y, rows, cols, offsets)
    return count_neighbors_recursive(grid, x, y, positions, 0)

def apply_rules_functional(cell_state, live_neighbors):
    if cell_state == 1:
        return 1 if live_neighbors in [2,3] else 0
    else:
        return 1 if live_neighbors == 3 else 0

def build_row_recursive(grid, row_idx, col_idx, cols):
    if col_idx >= cols:
        return []
    current_state = grid[row_idx][col_idx]
    live_neighbors = count_live_neighbors_functional(grid, row_idx, col_idx)
    new_cell = apply_rules_functional(current_state, live_neighbors)
    return [new_cell] + build_row_recursive(grid, row_idx, col_idx+1, cols)

def build_grid_recursive(grid, row_idx, rows, cols):
    if row_idx >= rows:
        return []
    new_row = build_row_recursive(grid, row_idx, 0, len(grid[0]))
    return [new_row] + build_grid_recursive(grid, row_idx+1, rows, len(grid[0]))

def next_generation_functional(grid):
    return build_grid_recursive(grid, 0, len(grid), len(grid[0]))

def evolve_generations_recursive(grid, n, history):
    if n == 0:
        return history
    next_grid = next_generation_functional(grid)
    return evolve_generations_recursive(next_grid, n-1, history + [next_grid])

def evolve_generations_functional(grid, n):
    return evolve_generations_recursive(grid, n, [grid])

def format_generation_output(history):
    output = ""
    for idx, grid in enumerate(history):
        output += f"Generation {idx}:\n"
        for row in grid:
            output += " ".join("●" if cell==1 else "○" for cell in row) + "\n"
        output += "\n"
    return output

# =====================================================================================================================================

# GUI
def run_simulation():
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

    initial_grid = generate_random_grid(rows, cols, density)
    output_text.delete(1.0, tk.END)

    if mode == "Functional":
        output_text.insert(tk.END, "=== FUNCTIONAL PARADIGM ===\n")
        history = evolve_generations_functional(initial_grid, generations)
    else:
        output_text.insert(tk.END, "=== IMPERATIVE PARADIGM ===\n")
        history = evolve_generations_imperative(initial_grid, generations)

    output_text.insert(tk.END, format_generation_output(history))
    alive_counts = [sum(sum(row) for row in grid) for grid in history]
    output_text.insert(tk.END, f"\n--- Statistics ---\n")
    output_text.insert(tk.END, f"Alive cells per generation: {alive_counts}\n")


root = tk.Tk()
root.title("Conway's Game of Life - Paradigm Comparison")
root.geometry("700x700")
root.configure(bg='#f0f7ff')

title_label = tk.Label(root, text="Conway's Game of Life", font=("Arial", 16, "bold"),
                       bg='#f0f7ff', fg='#5d7b93')
title_label.pack(pady=10)

control_frame = tk.Frame(root, bg='#f0f7ff')
control_frame.pack(pady=10)

label_style = {"font": ("Arial", 11), "bg": '#f0f7ff', "fg": '#7a9eb1'}

tk.Label(control_frame, **label_style, text="Paradigm:").grid(row=0, column=0, padx=5, sticky='e', pady=3)
mode_choice = ttk.Combobox(control_frame, values=["Functional", "Imperative"], width=15)
mode_choice.current(0)
mode_choice.grid(row=0, column=1, padx=5, pady=3)

tk.Label(control_frame, **label_style, text="Rows:").grid(row=1, column=0, padx=5, sticky='e', pady=3)
rows_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
rows_entry.insert(0, "10")
rows_entry.grid(row=1, column=1, padx=5, pady=3)

tk.Label(control_frame, **label_style, text="Columns:").grid(row=2, column=0, padx=5, sticky='e', pady=3)
cols_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
cols_entry.insert(0, "10")
cols_entry.grid(row=2, column=1, padx=5, pady=3)

tk.Label(control_frame, **label_style, text="Density (0-1):").grid(row=3, column=0, padx=5, sticky='e', pady=3)
density_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
density_entry.insert(0, "0.3")
density_entry.grid(row=3, column=1, padx=5, pady=3)

tk.Label(control_frame, **label_style, text="Generations:").grid(row=4, column=0, padx=5, sticky='e', pady=3)
generation_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
generation_entry.insert(0, "5")
generation_entry.grid(row=4, column=1, padx=5, pady=3)

run_button = tk.Button(root, text="▶ Run Simulation", command=run_simulation,
                       bg="#a8d5e2", fg="#2c3e50", font=("Arial", 12, "bold"),
                       padx=20, pady=5, relief=tk.FLAT, activebackground="#b8e5f2", activeforeground="#2c3e50")
run_button.pack(pady=15)

output_frame = tk.Frame(root, bg='#f0f7ff')
output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

scrollbar = tk.Scrollbar(output_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output_text = tk.Text(output_frame, height=30, width=80, font=("Courier", 10),
                      yscrollcommand=scrollbar.set, bg='#ffffff', fg='#5d7b93', insertbackground='#a8d5e2')
output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=output_text.yview)

info_label = tk.Label(root, text="● = alive cell  ○ = dead cell",
                      font=("Arial", 9), bg='#f0f7ff', fg='#7a9eb1')
info_label.pack(pady=5)

root.mainloop()
