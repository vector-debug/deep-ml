def match(taste, movie):
    ans = sum((p1*p2) for p1, p2 in zip(taste, movie))
    return ans
