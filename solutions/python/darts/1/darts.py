def score(x, y):
    d = ( (x)**2 + (y)**2 )**(1/2)
    if 0 <= d <= 1:
        return 10
    elif 1 < d <= 5:
        return 5
    elif 5 < d <= 10:
        return 1
    return 0
