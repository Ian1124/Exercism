def score(x, y):
    distence = ((x - 0) ** 2 + (y - 0) ** 2) ** 0.5
    if distence <= 1:
        return 10
    if distence <=5:
        return 5
    if distence <=10:
        return 1
    return 0;
