# Mean-Variance-Standard Deviation Calculator

A Python implementation of the **Mean-Variance-Standard Deviation Calculator** project from the freeCodeCamp *Data Analysis with Python* certification. Given a 9-element list of numbers, `calculate()` reshapes it into a `3×3` NumPy array and returns the mean, variance, standard deviation, max, min, and sum across columns (`axis=0`), rows (`axis=1`), and the flattened array.

## Project Structure

* `mean_var_std.py` — Contains the `calculate(data)` function, input validation (`ValueError` when length is not 9), and NumPy summary calculations converted to standard Python types.
* `main.py` — Runs a sample calculation and executes the unit tests in `test_module.py`.
* `test_module.py` — Unit tests verifying return structure, values, and error handling.

## How to Run

1. Make sure `numpy` is installed in your environment.
2. Open a terminal in the project folder and run:

   ```bash
   python main.py
   ```
