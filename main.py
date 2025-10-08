def gf2_adder(x: int, y: int) -> int:
    """
    Performs addition in GF(2).
    Equivalent to XOR operation.

    Parameters:
        x (int): Bit (0 or 1)
        y (int): Bit (0 or 1)

    Returns:
        int: Sum bit in GF(2)
    """
    return 0 if x == y else 1


def gf2_multiplier(a: list[int], b: list[int]) -> list[int]:
    """
    Multiplies two binary polynomials in GF(2).

    Example:
        [1,1,0,1] represents x³ + x² + 1

    Parameters:
        a (list[int]): First polynomial as list of bits
        b (list[int]): Second polynomial as list of bits

    Returns:
        list[int]: Resultant polynomial in GF(2)
    """
    result_length = len(a) + len(b) - 1
    result = [0] * result_length

    for i, bit in enumerate(b):
        if bit == 1:
            shifted = [0] * i + a + [0] * (len(b) - i - 1)
            result = [gf2_adder(result[j], shifted[j]) for j in range(result_length)]

    return result



# Example usage: multiplication in GF(2)
# Used during my internship for polynomial operations in binary field
first_term = gf2_multiplier([1, 1, 1], [1, 1, 1])
second_term = [1, 1]

result = gf2_multiplier(first_term, second_term)
print("Result:", result)
