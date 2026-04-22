reviews = [
    {"movie": "Inception", "user": "alice", "rating": 9},
    {"movie": "Dune", "user": "bob", "rating": 8},
    {"movie": "Inception", "user": "bob", "rating": 7},
    {"movie": "Interstellar","user":"alice", "rating": 10},
    {"movie": "Dune", "user": "charlie","rating": 9},
    {"movie": "Interstellar","user":"charlie","rating": 8},
]
movie_data = {}

for r in reviews:
    m = r["movie"]
    if m not in movie_data:
        movie_data[m] = [0, 0]  
    movie_data[m][0] += r["rating"]
    movie_data[m][1] += 1

avg_ratings = {}
for m in movie_data:
    total, count = movie_data[m]
    avg_ratings[m] = total / count

top_movie = max(avg_ratings, key=avg_ratings.get)

must_watch = [m for m in avg_ratings if avg_ratings[m] >= 8.5]

user_favs = {}

for r in reviews:
    u = r["user"]
    if u not in user_favs or r["rating"] > user_favs[u][1]:
        user_favs[u] = (r["movie"], r["rating"])

user_favs = {u: v[0] for u, v in user_favs.items()}

print(avg_ratings)
print(top_movie)
print(must_watch)
print(user_favs)