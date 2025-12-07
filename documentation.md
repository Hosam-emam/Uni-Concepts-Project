# Conway's Game of Life: A Digital Universe in a Box

Welcome to our implementation of Conway's Game of Life! This project is a fun and interactive way to explore a famous mathematical "game" that simulates the life, evolution, and emergent complexity of digital organisms.

## What is the Game of Life?

Imagine a vast grid of cells, like a checkerboard extending in all directions. Each cell on this grid can be in one of two states: "alive" or "dead". The "game" is not played by people, but by the grid itself, which evolves over discrete moments in time (called "generations") based on a few simple rules applied to every cell simultaneously.

For each cell, we count its eight immediate neighbors (the cells directly adjacent horizontally, vertically, and diagonally). The fate of the cell in the next generation is determined as follows:

1.  **Birth:** A dead cell with **exactly three** live neighbors will become a live cell. New life springs from the perfect conditions.
2.  **Survival:** A live cell with **two or three** live neighbors will survive and remain alive into the next generation. It has just enough company to thrive.
3.  **Death:**
    *   A live cell with **fewer than two** live neighbors dies, as if by "loneliness."
    *   A live cell with **more than three** live neighbors dies, as if by "overpopulation."

### The Magic of Emergent Patterns

From these simple, local rules, incredibly complex and beautiful patterns can emerge across the grid. It's a perfect example of "emergent behavior," where simple interactions create complex global phenomena. As you watch the simulation, you might see:

*   **Still Lifes:** Stable patterns that do not change from one generation to the next (e.g., blocks, beehives).
*   **Oscillators:** Patterns that repeat themselves over a cycle of a few generations, like a blinking light (e.g., blinkers, toads).
*   **Spaceships:** Patterns that move themselves across the grid as they evolve. The most famous of these is the "glider," a small 5-cell pattern that travels diagonally forever.

The Game of Life is a fascinating simulation that touches on ideas in computer science, biology, and philosophy. It is not a game you "win," but a captivating digital universe you get to create and observe.

## What Can You Do with This Program?

Our program provides a visual window into the Game of Life. You can:

*   **Start a Simulation:** Run the program to see the Game of Life in action.
*   **Customize Your World:** Before you start, you can decide:
    *   The size of the grid (how many rows and columns).
    *   The initial "density" of life (how many cells are alive at the start, placed randomly).
    *   How many "generations" (steps in time) you want to simulate.
*   **Watch it Evolve:** See the patterns of cells change on the screen with each generation.
*   **See Statistics:** The program will show you how many cells are alive at each step.

## How to Run It

1.  Make sure you have Python on your computer.
2.  Run the command: `python main.py`
3.  The program's window will appear. You can set your desired simulation parameters and then click "Run Simulation" to begin.

It's a simple way to explore a fascinating digital universe. Enjoy the show!

### A Look Under the Hood (For the Curious)

For those interested in the technical side, here’s a brief overview of how this project is built:

*   **Core Technology:** The application is written in **Python**. The graphical user interface (GUI) that you see and interact with is built using **Tkinter**, Python's standard library for creating desktop applications.

*   **Dual Paradigms:** A key feature of this project is that it implements the Game of Life logic in two different programming styles, or "paradigms":
    *   **Functional:** One version uses a functional approach, which relies on concepts like pure functions and recursion, avoiding direct changes to the data.
    *   **Imperative:** The other version uses an imperative approach, which is more traditional and uses loops and directly modifies the data to evolve the simulation step-by-step.
    You can switch between these two paradigms in the application to see how different programming styles can achieve the same result.

*   **Project Structure:** The code is organized to be clear and modular. The `main.py` file is the starting point that launches the application. The core logic and UI components are separated into a `src` directory, which contains the different modules for the GUI and the two logic implementations.
