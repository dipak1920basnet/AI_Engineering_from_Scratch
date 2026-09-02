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
        [sum(a[row][k] * b[k][col] for k in range(len(b))) for col in range(len(b[0]))]
        for row in range(len(a))
    ]


if __name__ == "__main__":
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    b = a
    print(mat_mul(a, b))

    R = rotation_2d(math.pi / 2)
    S = scaling_2d(2, 0.5)

    rotate_then_scale = mat_mul(S, R)
    scale_then_rotate = mat_mul(R, S)

    point = [1.0, 0.0]
    result1 = mat_vec_mul(rotate_then_scale, point)
    result2 = mat_vec_mul(scale_then_rotate, point)

    print(f"Rotate 90 then scale: ({result1[0]:.2f}, {result1[1]:.2f})")
    print(f"Scale then rotate 90: ({result2[0]:.2f}, {result2[1]:.2f})")
    print(f"Same? {result1 == result2}")
