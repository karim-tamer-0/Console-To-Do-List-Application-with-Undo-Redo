class Matrix:
    def __init__(self, grid):
        row_lengths=[len(row) for row in grid]
        if len(set(row_lengths)) != 1:
            raise ValueError('All rows must have the same length')
        self.grid = grid
        self.height = len(grid)
        self.width = row_lengths[0]

    def __str__(self):
        result=""
        for row in self.grid:
            result+=" ".join(str(x)for x in row)+"\n"
        return result.strip()

    def __repr__(self):
        return f"Matrix({self.grid})"

    def __getitem__(self, idx):
        if isinstance(idx, int):
            if 0 <= idx < self.height:
                return Matrix([self.grid[idx][:]])
            else:
                raise IndexError("Row index out of range.")
        elif isinstance(idx, tuple) and len(idx) == 2:  # mat[row, col]
            row, col = idx
            if 0 <= row < self.height and 0 <= col < self.width:
                return self.grid[row][col]
            else:
                raise IndexError("Row or column index out of range.")
        else:
            raise TypeError("Invalid index type.")

    def __setitem__(self, idx, value):
        if isinstance(idx, int):
            if not isinstance(value, list) or len(value) != self.width:
                raise ValueError(f"Row must be a list of length {self.width}.")
            if 0 <= idx < self.height:
                self.grid[idx] = value[:]
            else:
                raise IndexError("Row index out of range.")
        elif isinstance(idx, tuple) and len(idx) == 2:
            row, col = idx
            if 0 <= row < self.height and 0 <= col < self.width:
                self.grid[row][col] = value
            else:
                raise IndexError("Row or column index out of range.")
        else:
            raise TypeError("Invalid index type.")

    def __add__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Can only add another Matrix")
        if self.height != other.height or self.width != other.width:
            raise ValueError("Matrix dimensions must match for addition.")
        result = [
            [self.grid[i][j] + other.grid[i][j] for j in range(self.width)]
            for i in range(self.height)
        ]
        return Matrix(result)

    def __sub__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Can only subtract another Matrix")
        if self.height != other.height or self.width != other.width:
            raise ValueError("Matrix dimensions must match for subtraction.")
        result = [
            [self.grid[i][j] - other.grid[i][j] for j in range(self.width)]
            for i in range(self.height)
        ]
        return Matrix(result)

    def __matmul__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Matrix multiplication requires another Matrix.")
        if self.width != other.height:
            raise ValueError("Matrix multiplication not possible: A.width must equal B.height.")
        result = [
            [
                sum(self.grid[i][k] * other.grid[k][j] for k in range(self.width))
                for j in range(other.width)
            ]
            for i in range(self.height)
        ]
        return Matrix(result)

    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            result = [
                [self.grid[i][j] * scalar for j in range(self.width)]
                for i in range(self.height)
            ]
            return Matrix(result)
        else:
            return NotImplemented

    def is_square(self):
        return self.height == self.width

    def get_minor(self, r, c):
        minor = [
            [self.grid[i][j] for j in range(self.width) if j != c]
            for i in range(self.height) if i != r
        ]
        return Matrix(minor)

    def determinant(self):
        if not self.is_square():
            raise ValueError("Determinant is only defined for square matrices.")

        if self.height == 1:
            return self.grid[0][0]
        if self.height == 2:
            return self.grid[0][0] * self.grid[1][1] - self.grid[0][1] * self.grid[1][0]

        det = 0
        for c in range(self.width):
            sign = (-1) ** c
            minor = self.get_minor(0, c)
            det += sign * self.grid[0][c] * minor.determinant()
        return det

    def transpose(self):
        transposed_grid = [[self.grid[j][i] for j in range(self.height)] for i in range(self.width)]
        return Matrix(transposed_grid)


A = Matrix([
    [1, 2],
    [3, 4]
])

B = Matrix([
    [5, 6],
    [7, 8]
])

C = A + B
print("A + B =")
print(C)

D = A - B
print("A - B =")
print(D)

E = A * 2
print("A * 2 =")
print(E)

G = A @ B
print("A @ B =")
print(G)

print("Transpose of A:")
print(A.transpose())

print("Determinant of A:", A.determinant())

print("Element at A[0, 1]:", A[0, 1])
A[0, 1] = 99
print("Modified A:")
print(A)

print("Entire row 0:", A[0])

C = Matrix([[1, 2, 3], [4, 5, 6]])
try:
    A + C
except ValueError as e:
    print("Caught Error:", e)