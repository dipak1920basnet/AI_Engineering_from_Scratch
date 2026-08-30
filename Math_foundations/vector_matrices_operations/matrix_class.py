from __future__ import annotations


class Matrix:

    def __init__(self, matrix):
        self.matrix = matrix
        self.row = len(matrix)
        self.column = len(matrix[0])
        self.shape = (self.row, self.column)

    def __repr__(self):
        pass

    def __add__(self, other: Matrix) -> Matrix:
        matrix = []
        for i in range(self.row):
            added_row = []
            for j in range(self.column):
                added_row.append(self.matrix[i][j] + other.matrix[i][j])
            matrix.append(added_row)
        return Matrix(matrix)

    def __sub__(self, other):
        matrix = [
            [self.matrix[i][j] - other.matrix[i][j] for j in range(self.column)]
            for i in range(self.row)
        ]
        return Matrix(matrix)

    def scalar_multiply(self, scalar: float | int) -> Matrix:
        scaled = [
            [scalar * self.matrix[i][j] for j in range(self.column)]
            for i in range(self.row)
        ]
        return Matrix(scaled)

    def element_wise_multiply(self, other: Matrix) -> Matrix:
        pass

    def matmul(self, other: Matrix) -> Matrix:
        pass

    def transpose(self):
        pass

    def determinant(self):
        pass

    def inverse_2x2(self):
        pass

    @staticmethod
    def identity(n):
        pass
