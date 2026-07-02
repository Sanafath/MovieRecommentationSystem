


from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load saved files
model = pickle.load(open("model.pkl", "rb"))
tfidf = pickle.load(open("vectorizer.pkl", "rb"))
movies = pickle.load(open("movies.pkl", "rb"))
vectors = pickle.load(open("vectors.pkl", "rb"))


from difflib import get_close_matches

def recommend(movie):
    movie = movie.strip()

    # Check if movie exists
    if movie not in movies['title'].values:

        suggestions = get_close_matches(
            movie,
            movies['title'].tolist(),
            n=5,
            cutoff=0.5
        )

        if suggestions:
            return suggestions
        else:
            return ["Movie not found!"]

    # Find movie index
    movie_index = movies[movies['title'] == movie].index[0]

    # Find nearest neighbours
    distances, indices = model.kneighbors(
        vectors[movie_index],
        n_neighbors=6
    )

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