import numpy as np


def get_matrix(name):
    print(f"\nEnter matrix {name}:")
    rows = int(input("Number of rows: "))
    cols = int(input("Number of columns: "))
    print(f"Enter the {rows * cols} elements row by row, separated by spaces:")
    data = list(map(float, input().split()))

    if len(data) != rows * cols:
        print("The length of data must be equal to the number of rows*columns.Try again.")
        return get_matrix(name)  # recursively ask again

    matrix = np.array(data).reshape(rows, cols)
    return matrix


def menu():
    print("1= Add matrices")
    print("2= Subtract matrices")
    print("3= Multiply matrices")
    print("4= Transpose a matrix")
    print("5= Determinant")
    print("6= Inverse")
    print("0= Quit")


while True:
    menu()
    choice = input("Pick an option: ")

    if choice in ["1", "2", "3"]:
        A = get_matrix("A")
        B = get_matrix("B")

        if choice == "1":
            if A.shape != B.shape:
                print("Oops! Addition requires matrices of the same size.")
            else:
                print("Result of A + B:\n", A + B)
        elif choice == "2":
            if A.shape != B.shape:
                print("Oops! Subtraction requires matrices of the same size.")
            else:
                print("Result of A - B:\n", A - B)
        elif choice == "3":
            if A.shape[1] != B.shape[0]:
                print("Can't multiply these matrices! Columns of A must match rows of B.")
            else:
                print("Result of A * B:\n", np.dot(A, B))

    elif choice in ["4", "5", "6"]:
        A = get_matrix("A")
        if choice == "4":
            print("Transpose of A:\n", A.T)
        elif choice == "5":
            if A.shape[0] != A.shape[1]:
                print("Determinant needs a square matrix!")
            else:
                print("Determinant of A:", np.linalg.det(A))
        elif choice == "6":
            if A.shape[0] != A.shape[1]:
                print("Inverse needs a square matrix!")
            else:
                try:
                    inv = np.linalg.inv(A)
                    print("Inverse of A:\n", inv)
                except np.linalg.LinAlgError:
                    print("This matrix is singular (not invertible).")

    elif choice == "0":
        print("Exiting...")
        break
    else:
        print("Wrong input. Please enter a valid input.")