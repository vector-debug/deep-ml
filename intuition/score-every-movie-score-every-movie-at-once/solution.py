def scores(movies, taste):
    score = []
    for movie in movies:
        score.append(sum(p1 * p2 for p1, p2 in zip(movie, taste)))
    return score