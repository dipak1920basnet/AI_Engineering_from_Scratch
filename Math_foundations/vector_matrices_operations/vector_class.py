from __future__ import annotations


class Vector:

    def __init__(self, components):
        self.component = components
        self.shape = len(self.component)

    def __repr__(self):
        pass

    def __add__(self, other: Vector) -> Vector:
        result = [self.component[i] + other.component[i] for i in range(self.shape)]
        return Vector(result)

    def __sub__(self, other: Vector) -> Vector:
        result = [a - b for a, b in zip(self.component, other.component)]
        return Vector(result)

    def __mul__(self, scalar: int | float) -> Vector:
        result = [scalar * a for a in self.component]
        return Vector(result)

    def dot(self, other: Vector) -> Vector:
        return sum([a * b for a, b in zip(self.component, other.component)])

    def magnitude(self):
        result = sum([i**2 for i in self.component]) ** 0.5
        return result
