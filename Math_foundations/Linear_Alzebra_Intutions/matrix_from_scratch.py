from __future__ import annotations


class Matrix:
    def __init__(self, components):
        self.component = components
        self.dim = (len(self.component), len(self.component[0]))

    def __matmul__(self, other: Matrix):

        # access row
        matrix = []
        for i in range(self.dim[0]):
            # access column
            row = []
            for j in range(self.dim[1]):
                ans = 0
                for k in range(0,self.dim[1]):
                    row_data = self.component[i][k]
                    column_data = other.component[j][k]
                    ans += row_data*column_data
                row.append(ans)
            matrix.append(row)
        
        return matrix

    def tranpose(self):
        result = []
        for i in range(self.dim[1]):
            trans = []
            for j in range(self.dim[0]):
                trans.append(self.component[j][i])
            result.append(trans)
        return result

    def __repr__(self):
        return f"dimensions: {self.dim}"


if __name__ == "__main__":
    # matrix_data = [[1, 2, 3], [4,5,6],[3, 4, 5]]
    # matrix_data = [[3, 2], [1, 3], [4, 5]]
    matrix_data = [[1, 2], [2, 3]]

    matrix = Matrix(matrix_data)
    print(matrix @ Matrix(matrix_data))
    # print(matrix)
    print(matrix.tranpose())
