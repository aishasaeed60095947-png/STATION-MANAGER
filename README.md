# Station Manager

A mini terminal-based "Station Manager" built with Python, demonstrating core Object-Oriented Programming (OOP) principles like Abstraction and Polymorphism.

## Features

- **Abstract Base Class**: Uses `StationAsset` as a blueprint for all station assets.
- **Inheritance**: Subclasses like `FuelDispenser` and `CarWash` inherit from the base class.
- **Polymorphism**: Enforces `calculate_revenue()` with different logic for each asset type.
- **Revenue Calculation**: Automatically calculates the total revenue for all station assets.

## How to Run

1.  Make sure you have Python installed.
2.  Clone the repository:
    ```bash
    git clone https://github.com/aishasaeed60095947-png/STATION-MANAGER.git
    cd STATION-MANAGER
    ```
3.  Run the main script:
    ```bash
    python main.py
    ```

## Project Structure

- `models.py`: Contains the `StationAsset` abstract class and its implementations (`FuelDispenser`, `CarWash`).
- `main.py`: The entry point for the application, handling asset creation and revenue reporting.
- `.gitignore`: Excludes unnecessary files from the repository.

## Author

- **aishasaeed60095947-png**
- Email: aishasaeed60095947@gmail.com
