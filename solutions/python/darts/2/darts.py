def score(x, y):
    distenceXY = ((x - 0) ** 2 + (y - 0) ** 2) ** 0.5
    """find the distence form (x,y) to (0,0)"""
    if distenceXY <= 1:
        return 10
    if distenceXY<=5:
        return 5
    if distenceXY <=10:
        return 1
    return 0;
