from __future__ import annotations


class Vector:

    def __init__(self, components: list) -> None:
        self.components = components
        self.dim = len(self.components)

    def __str__(self):
        return f"vector components: {self.components}\nvector dimensions: {self.dim}"

    def __add__(self, other: Vector) -> Vector:
        if self.dim != other.dim:
            raise ValueError("The dimensions of vectors arent equal")

        result = [self.components[i] + other.components[i] for i in range(self.dim)]
        return Vector(result)

    def __sub__(self, other: Vector) -> Vector:
        if self.dim != other.dim:
            raise ValueError("The dimensions of vectors arent equal")

        result = [self.components[i] - other.components[i] for i in range(self.dim)]
        return Vector(result)

    def __mul__(self, other):
        if self.dim != other.dim:
            raise ValueError("The dimensions of vectors arent equal")

        result = [a*b for a, b in zip(self.components, other.components)]
        return Vector(result)

    def dot_product(self, *other: Vector) -> int | float:
        multiple = self
        for vector in other:
            if self.dim != vector.dim:
                raise ValueError("The dimensions of vectors arent equal")
            multiple *= vector
        return sum(multiple.components)


if __name__ == "__main__":
    l1 = [1, 2, 3]
    l2 = [2, 3, 4]
    l3 = [3, 4, 5]
    v1 = Vector(l1)
    v2 = Vector(l2)
    v3 = Vector(l3)
    result = v1 + v2 - v3
    if result:
        print(result)

    print(result.dim)

    dot_product = v1.dot_product(v2, v3)
    print(dot_product)
