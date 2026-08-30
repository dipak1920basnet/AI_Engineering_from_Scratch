from vector_from_scratch import Vector



def get_projection(a: Vector, b: Vector) -> Vector:
    """
    returns the projection of a on b
    """

    numerator = a.dot_product(b)
    denominator = b.dot_product(b)
    scalar = numerator / denominator

    projection = [i / scalar for i in b.components]
    return Vector(projection)


def gram_schmidt(vectors: list[Vector]) -> list[Vector]:
    # take the first vector and normalize it
    orthonormal: list[Vector] = []
    for i in range(len(vectors)):
        vector: Vector = vectors[i]
        if len(orthonormal) == 0:
            orthonormal.append(vector.normalize())
        else:
            current:Vector = vector
            for j in range(len(orthonormal)):
                current -= get_projection(current,orthonormal[j])

            if current.magnitude() < 1e-10:
                continue
        
            normalized_current = current.normalize()
            orthonormal.append(normalized_current)
    return orthonormal

if __name__ == "__main__":
    v1 = Vector([1, 0, 0])
    v2 = Vector([1, 1, 0])
    v3 = Vector([1, 1, 1])
    basis = gram_schmidt([v1, v2, v3])
    print(basis)