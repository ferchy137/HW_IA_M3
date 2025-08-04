def es_primo(num: int) -> bool:
    """
    Determines if a given number is prime.

    Args:
        num (int): The number to check for primality.

    Returns:
        bool: True if `num` is prime, False otherwise.

    Raises:
        TypeError: If `num` is not an integer.
    """
    if not isinstance(num, (int, float)):
        raise TypeError("Input must be an integer or float")
    if isinstance(num, float):
        num = round(num, 2)
        if not num.is_integer():
            raise ValueError("Input must be a whole number after rounding to 2 decimals")
        num = int(num)
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    print(es_primo(5))
