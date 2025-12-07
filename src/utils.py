import random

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
