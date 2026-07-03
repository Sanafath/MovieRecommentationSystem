


from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load saved files
model = pickle.load(open("model.pkl", "rb"))
tfidf = pickle.load(open("vectorizer.pkl", "rb"))
movies = pickle.load(open("movies.pkl", "rb"))
vectors = pickle.load(open("vectors.pkl", "rb"))


from difflib import get_close_matches

from difflib import get_close_matches

def recommend(movie):
    movie = movie.strip()
    movie_lower = movie.lower()

    movie_titles_lower = movies['title'].str.lower()

    if movie_lower not in movie_titles_lower.values:
        return ["Movie not found!"]

    movie_index = movie_titles_lower[movie_titles_lower == movie_lower].index[0]

    distances, indices = model.kneighbors(vectors[movie_index], n_neighbors=6)

    recommendations = []

    for i in indices.flatten()[1:]:
        recommendations.append(movies.iloc[i].title)

    return recommendations

    # Get the correct movie index
    movie_index = movie_titles_lower[movie_titles_lower == movie_lower].index[0]

    distances, indices = model.kneighbors(vectors[movie_index], n_neighbors=6)

    recommendations = []
    for i in indices.flatten()[1:]:
        recommendations.append(movies.iloc[i].title)

    return recommendations

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/recommend', methods=['POST'])
def recommend_movie():

    movie = request.form['movie']

    recommendations = recommend(movie)

    return render_template(
        "index.html",
        recommendations=recommendations,
        movie=movie
    )


if __name__ == '__main__':
    app.run(debug=True)