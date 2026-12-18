import math
def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if not isinstance(number, int) or number <= 0:
        raise ValueError('Classification is only possible for positive integers.')
    if number == 1:
        return 'deficient'
    s = {1}
    limit = math.isqrt(number) + 1
    for index in range(2,limit): 
        if number % index == 0:
            s.add(index)
            s.add(number // index)
    total = sum(s)
    if number == total:
        return 'perfect' 
    if number < total:
        return 'abundant'
    return 'deficient'
