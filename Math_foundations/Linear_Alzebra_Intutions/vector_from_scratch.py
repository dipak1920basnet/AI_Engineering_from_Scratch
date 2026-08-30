from __future__ import annotations
import math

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

        result = [a * b for a, b in zip(self.components, other.components)]
        return Vector(result)

    def dot_product(self, *other: Vector) -> int | float:
        multiple = self
        for vector in other:
            if self.dim != vector.dim:
                raise ValueError("The dimensions of vectors arent equal")
            multiple *= vector
        return sum(multiple.components)

    def magnitude(self):
        return sum([i**2 for i in self.components]) ** 0.5

    def normalize(self) -> Vector:
        magnitude = self.magnitude()
        result = [i / magnitude for i in self.components]
        return Vector(result)

    def cosine_similarity(self, *other: tuple[Vector]):
        vectors = [self] + list(other)
        similarity = []
        n = len(vectors)
        for i in range(len(vectors)):
            # similar = []
            for j in range(i + 1, len(vectors)):
                product = vectors[i].dot_product(vectors[j])
                magnitude_one = vectors[i].magnitude()
                magnitude_two = vectors[j].magnitude()
                similarity.append(product / (magnitude_one * magnitude_two))

            # similarity.append(similar)
        return similarity

    def __repr__(self):
        return f"Vector({self.components})"

    def get_angle(self, other):
        cosine_Value = self.cosine_similarity(other)
        angle  = math.degrees(math.acos(cosine_Value))
        return angle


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
    print(v1.normalize())
    cosine_similarity = v1.cosine_similarity(v2, v3)
    print(cosine_similarity)
