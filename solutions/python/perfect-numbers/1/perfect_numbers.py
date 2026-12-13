def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number > 0:
        factors = []
        for i in range(1,number):
            if number % i == 0:
                factors.append(i)
        total = sum(factors)
        if number == total:
            return "perfect"
        if number > total:
            return "deficient"
        return "abundant"
    raise ValueError("Classification is only possible for positive integers.")