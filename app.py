from flask import Flask, request, jsonify
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from werkzeug.serving import run_simple

app = Flask(__name__)

# Load data
df = pd.read_csv('ratings.csv')

# Prepare user-movie matrix
user_item = df.pivot(index='user_id', columns='movie_id', values='rating').fillna(0)

# Fit KNN model
model = NearestNeighbors(metric='cosine', algorithm='brute')
model.fit(user_item)

def recommend(user_id, n=3):
    # If user is new
    if user_id not in user_item.index:
        return []
    idx = user_item.index.get_loc(user_id)
    distances, indices = model.kneighbors(user_item.iloc[idx].values.reshape(1, -1), n_neighbors=n+1)
    similar_users = user_item.index[indices.flatten()[1:]]
    recommended_movies = []
    user_movies = user_item.loc[user_id]

    for sim_user in similar_users:
        sim_user_movies = user_item.loc[sim_user]
        # Find movies the user hasn't seen, but similar users liked
        unseen_movies = sim_user_movies[(user_movies == 0) & (sim_user_movies > 0)]
        top_movies = unseen_movies.sort_values(ascending=False).index.tolist()
        for movie in top_movies:
            if movie not in recommended_movies:
                recommended_movies.append(movie)
            if len(recommended_movies) >= n:
                break
        if len(recommended_movies) >= n:
            break
    return recommended_movies

@app.route('/recommend', methods=['GET'])
def get_recommendation():
    user_id_str = request.args.get('user_id')
    n_str = request.args.get('n', '3')

    if not user_id_str or not user_id_str.isdigit():
        return jsonify({'error': 'Invalid user_id provided'}), 400
    
    if not n_str or not n_str.isdigit():
        return jsonify({'error': 'Invalid n provided'}), 400

    user_id = int(user_id_str)
    n = int(n_str)
    
    recs = recommend(user_id, n)
    return jsonify({'user_id': user_id, 'recommendations': recs})

if __name__ == '__main__':
    run_simple('localhost', 5000, app, use_reloader=False, use_debugger=False)
