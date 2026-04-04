# Matrix Calculator

A command-line matrix calculator built with Python and NumPy. Supports common linear algebra operations with input validation and error handling.

## Features

- **Addition & Subtraction** — validates matching dimensions before operating
- **Multiplication** — validates column/row compatibility (dot product)
- **Transpose** — works on any matrix shape
- **Determinant** — enforces square matrix requirement
- **Inverse** — enforces square matrix, catches singular matrices gracefully

## Usage

```bash
python matrix_calculator.py
```

You'll see an interactive menu:

```
1= Add matrices
2= Subtract matrices
3= Multiply matrices
4= Transpose a matrix
5= Determinant
6= Inverse
0= Quit
```

Enter elements row by row, space-separated. Example for a 2x2 matrix:

```
Number of rows: 2
Number of columns: 2
Enter the 4 elements row by row, separated by spaces:
1 2 3 4
```

## Requirements

```bash
pip install numpy
```

## Stack

Python · NumPy
