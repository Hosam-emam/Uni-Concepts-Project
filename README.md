# Conway's Game of Life: A Paradigm Comparison

This project provides an implementation of Conway's Game of Life, designed to serve as a practical comparison between the functional and imperative programming paradigms. The application features a graphical user interface (GUI) built with `tkinter` for visualizing the simulation.

## Features

- **Dual Paradigm Implementation**: The core logic is available in both functional (recursive, stateless) and imperative (iterative, stateful) styles.
- **Interactive GUI**: A user-friendly interface allows for easy control and visualization of the simulation.
- **Customizable Simulations**: Users can adjust grid dimensions, initial cell density, and the number of generations.
- **Performance Statistics**: The application provides a summary of the number of live cells in each generation, offering insights into the simulation's evolution.

## Getting Started

### Prerequisites

Ensure you have Python 3.12 or a newer version installed on your system. You can download it from the official [Python website](https://www.python.org/downloads/).

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```
2.  **Navigate to the project directory:**
    ```bash
    cd <project-directory>
    ```

## Usage

To run the application, execute the following command in your terminal:

```bash
python main.py
```

This will launch the GUI, where you can configure and run the simulation.

## In-Depth Explanation

This project showcases two distinct approaches to implementing Conway's Game of Life:

- **Functional Approach**: This implementation, found in the `src/functional` directory, relies on pure functions, recursion, and immutability. It avoids side effects and state changes, providing a declarative and predictable model.
- **Imperative Approach**: This implementation, located in the `src/imperative` directory, uses loops, mutable state, and explicit step-by-step instructions. It offers a more traditional and often more performant way of handling the simulation's logic.

By comparing these two paradigms, developers can gain a deeper understanding of their respective strengths and trade-offs.

## Project Structure

The project is organized as follows:

```
.
├── src
│   ├── functional
│   │   └── logic.py
│   ├── gui
│   │   └── main_window.py
│   └── imperative
│       └── logic.py
├── main.py
├── pyproject.toml
└── README.md
```

- **`src/`**: Contains the core source code for the application.
  - **`functional/`**: Holds the functional implementation of the Game of Life.
  - **`gui/`**: Contains the `tkinter`-based GUI.
  - **`imperative/`**: Contains the imperative implementation of the Game of Life.
- **`main.py`**: The entry point for the application.
- **`pyproject.toml`**: The project's configuration file.
- **`README.md`**: This file.

## Contributing

Contributions are welcome! If you have any suggestions or improvements, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.
