import sympy as sp
from transform import mat_vec_mul


def eigenvalues_2x2(matrix):
    a, b = matrix[0]
    c, d = matrix[1]

    trace = a + d
    det = (a * d) - (b * c)

    discriminant = trace**2 - 4 * det

    if discriminant < 0:
        real = trace / 2
        imag = (-discriminant) ** 0.5 / 2
        return (complex(real, imag), complex(real, -imag))

    sqrt_dis = discriminant**0.5

    lambda_1 = (trace + sqrt_dis) / 2
    lambda_2 = (trace - sqrt_dis) / 2

    return lambda_1, lambda_2


def eigenvector_2x2(matrix, eigenvalue):
    a, b = matrix[0]
    c, d = matrix[1]

    x = sp.symbols("x")
    y = sp.symbols("y")

    eq_1 = sp.Eq((a - eigenvalue) * x + (b * y), 0)
    eq_2 = sp.Eq((d - eigenvalue) * y + (c * x), 0)

    solution = sp.solve([eq_1, eq_2], [x, y])

    return solution


A = [[2, 1], [1, 2]]
vals = eigenvalues_2x2(A)
print(f"Matrix: {A}")
print(f"Eigenvalues: {vals[0]:.4f}, {vals[1]:.4f}")