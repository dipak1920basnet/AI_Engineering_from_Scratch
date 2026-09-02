import math


def rotation_2d(theta):
    sin, cos = math.sin(theta), math.cos(theta)
    return [[cos, -sin], [sin, cos]]


def scaling_2d(sx, sy):
    return [[sx, 0], [0, sy]]


def shearing_2d(kx, ky):
    return [[1, kx], [ky, 1]]


def reflection_x():
    return [[1, 0], [0, -1]]


def reflection_y():
    return [[-1, 0], [0, 1]]


def mat_vec_mul(matrix, vector):
    return [
        sum([matrix[row][col] * vector[col] for col in range(len(matrix[row]))])
        for row in range(len(matrix))
    ]


def mat_mul(a, b):
    return [
        sum(a[row][col] * b[col][row] for col in range(len(a[row])))
        for row in range(len(a))
    ]


if __name__ == "__main__":
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    b = a
    print(mat_mul(a, b))
