def distance(a, b):
    squared_diffs = sum((p1 - p2)**2 for p1, p2 in zip(a, b))
    return squared_diffs**0.5
