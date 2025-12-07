import tkinter as tk
from tkinter import ttk

from src.functional.logic import evolve_generations_functional
from src.imperative.logic import evolve_generations_imperative
from src.utils import generate_random_grid, format_generation_output


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Conway's Game of Life - Paradigm Comparison")
        self.root.geometry("700x700")

        # Pastel color scheme
        self.root.configure(bg='#f0f7ff')  # Light pastel blue background

        # Title
        title_label = tk.Label(
            self.root,
            text="Conway's Game of Life",
            font=("Arial", 16, "bold"),
            bg='#f0f7ff',
            fg='#5d7b93'  # Pastel blue text
        )
        title_label.pack(pady=10)

        # Control frame
        control_frame = tk.Frame(self.root, bg='#f0f7ff')
        control_frame.pack(pady=10)

        # Pastel style for labels
        label_style = {"font": ("Arial", 11), "bg": '#f0f7ff', "fg": '#7a9eb1'}

        # Mode selection
        tk.Label(control_frame, **label_style, text="Paradigm:").grid(row=0, column=0, padx=5, sticky='e', pady=3)
        self.mode_choice = ttk.Combobox(control_frame, values=["Functional", "Imperative"], width=15)
        self.mode_choice.current(0)
        self.mode_choice.grid(row=0, column=1, padx=5, pady=3)

        # Grid dimensions
        tk.Label(control_frame, **label_style, text="Rows:").grid(row=1, column=0, padx=5, sticky='e', pady=3)
        self.rows_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
        self.rows_entry.insert(0, "10")
        self.rows_entry.grid(row=1, column=1, padx=5, pady=3)

        tk.Label(control_frame, **label_style, text="Columns:").grid(row=2, column=0, padx=5, sticky='e', pady=3)
        self.cols_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
        self.cols_entry.insert(0, "10")
        self.cols_entry.grid(row=2, column=1, padx=5, pady=3)

        # Density
        tk.Label(control_frame, **label_style, text="Density (0-1):").grid(row=3, column=0, padx=5, sticky='e', pady=3)
        self.density_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
        self.density_entry.insert(0, "0.3")
        self.density_entry.grid(row=3, column=1, padx=5, pady=3)

        # Generations
        tk.Label(control_frame, **label_style, text="Generations:").grid(row=4, column=0, padx=5, sticky='e', pady=3)
        self.generation_entry = tk.Entry(control_frame, width=17, bg='#ffffff', fg='#5d7b93')
        self.generation_entry.insert(0, "5")
        self.generation_entry.grid(row=4, column=1, padx=5, pady=3)

        # Run button with pastel colors
        run_button = tk.Button(
            self.root,
            text="▶ Run Simulation",
            command=self.run_simulation,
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
        output_frame = tk.Frame(self.root, bg='#f0f7ff')
        output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(output_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.output_text = tk.Text(
            output_frame,
            height=30,
            width=80,
            font=("Courier", 10),
            yscrollcommand=scrollbar.set,
            bg='#ffffff',  # White background for text
            fg='#5d7b93',  # Pastel blue text
            insertbackground='#a8d5e2'  # Pastel blue cursor
        )
        self.output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.output_text.yview)

        # Info label with new symbols
        info_label = tk.Label(
            self.root,
            text="● = alive cell  ○ = dead cell",
            font=("Arial", 9),
            bg='#f0f7ff',
            fg='#7a9eb1'
        )
        info_label.pack(pady=5)

    def run_simulation(self):
        """Main simulation runner"""
        mode = self.mode_choice.get()
        try:
            generations = int(self.generation_entry.get())
            rows = int(self.rows_entry.get())
            cols = int(self.cols_entry.get())
            density = float(self.density_entry.get())
        except ValueError:
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(tk.END, "Error: Please enter valid numbers!")
            return

        # Generate initial grid
        initial_grid = generate_random_grid(rows, cols, density)

        # Clear output
        self.output_text.delete(1.0, tk.END)

        # Run simulation based on selected paradigm
        if mode == "Functional":
            self.output_text.insert(tk.END, "=== FUNCTIONAL PARADIGM ===\n")
            self.output_text.insert(tk.END, "Using: Pure functions, immutability, recursion\n\n")
            history = evolve_generations_functional(initial_grid, generations)
        else:  # Imperative
            self.output_text.insert(tk.END, "=== IMPERATIVE PARADIGM ===\n")
            self.output_text.insert(tk.END, "Using: Loops, state mutation, step-by-step\n\n")
            history = evolve_generations_imperative(initial_grid, generations)

        # Display results
        output = format_generation_output(history)
        self.output_text.insert(tk.END, output)

        # Show statistics
        alive_counts = [sum(sum(row) for row in grid) for grid in history]
        self.output_text.insert(tk.END, f"\n--- Statistics ---\n")
        self.output_text.insert(tk.END, f"Alive cells per generation: {alive_counts}\n")
