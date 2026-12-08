def is_armstrong_number(number):
    st = list(str(number))
    n = [int(i) for i in st]
    l = len(n)
    sq = [i ** l for i in n]
    if sum(sq) == number:
        return True
    return False