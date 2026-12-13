import json


def search_movies_by_keywords(keywords):
    movies_data = json.load(open("data/movies.json", "r"))
    results = []
    for movie in movies_data["movies"]:
        if keywords.lower() in movie["title"].lower():
            results.append(movie)
    return sorted(results, key=lambda x: x["title"])
